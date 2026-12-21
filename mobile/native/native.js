// Pont natif : abonnements (RevenueCat), rappels de prière (notifications locales).
import { Capacitor, registerPlugin } from '@capacitor/core';
import { Purchases, LOG_LEVEL } from '@revenuecat/purchases-capacitor';
import { LocalNotifications } from '@capacitor/local-notifications';
import { App } from '@capacitor/app';
import { RC_IOS_KEY, RC_ANDROID_KEY, ENTITLEMENT, MANAGE_URL_IOS, MANAGE_URL_ANDROID } from './config.js';

if (Capacitor.isNativePlatform()) {
  const platform = Capacitor.getPlatform();
  const N = (window.TDNative = { ready: false, premium: false, isNative: true });
  const rerender = () => { try { document.dispatchEvent(new Event('td-rerender')); } catch (e) {} };

  // ---------- RevenueCat ----------
  const setInfo = (info) => { N.premium = !!(info && info.entitlements && info.entitlements.active && info.entitlements.active[ENTITLEMENT]); };
  async function initPurchases() {
    try {
      const key = platform === 'ios' ? RC_IOS_KEY : RC_ANDROID_KEY;
      if (!key || key.includes('REMPLACE')) return; // pas encore configuré : la carte Premium reste cachée
      await Purchases.setLogLevel({ level: LOG_LEVEL.WARN });
      await Purchases.configure({ apiKey: key });
      const { customerInfo } = await Purchases.getCustomerInfo();
      setInfo(customerInfo);
      N.ready = true;
      await Purchases.addCustomerInfoUpdateListener((info) => { setInfo(info); rerender(); });
      syncUser();
    } catch (e) { console.warn('RevenueCat', e); }
  }
  // Associe l'acheteur au compte Supabase pour retrouver l'abonnement sur un autre téléphone.
  async function syncUser() {
    try {
      const sb = window.__td && window.__td.sb && window.__td.sb();
      if (!sb || !N.ready) return;
      const { data } = await sb.auth.getSession();
      const id = data && data.session && data.session.user && data.session.user.id;
      if (id) { const r = await Purchases.logIn({ appUserID: id }); setInfo(r.customerInfo); }
    } catch (e) {}
  }
  N.buy = async (plan) => {
    try {
      const { current } = await Purchases.getOfferings();
      const want = { y: 'ANNUAL', m: 'MONTHLY', l: 'LIFETIME' }[plan];
      const pk = (current && current.availablePackages) || [];
      const pkg = pk.find((x) => x.packageType === want) || pk[0];
      if (!pkg) { alert('Aucune offre disponible pour le moment.'); return; }
      const r = await Purchases.purchasePackage({ aPackage: pkg });
      setInfo(r.customerInfo);
    } catch (e) { if (!e || !e.userCancelled) alert("L'achat n'a pas abouti. Aucun montant n'a été débité."); }
  };
  N.restore = async () => {
    try { const r = await Purchases.restorePurchases(); setInfo(r.customerInfo); alert(N.premium ? 'Abonnement restauré.' : 'Aucun achat à restaurer.'); }
    catch (e) { alert('Restauration impossible pour le moment.'); }
  };
  N.manage = () => window.open(platform === 'ios' ? MANAGE_URL_IOS : MANAGE_URL_ANDROID, '_system');

  // ---------- Rappels de prière ----------
  const NAMES = { fajr: 'Fajr', dhuhr: 'Dhuhr', asr: 'Asr', maghrib: 'Maghrib', isha: 'Isha' };
  function tzOffsetMs(ms, tz) {
    const f = new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric' });
    const p = Object.fromEntries(f.formatToParts(new Date(ms)).map((x) => [x.type, +x.value]));
    return Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute, p.second) - ms;
  }
  function atLocal(y, m, d, h, tz) {
    const guess = Date.UTC(y, m - 1, d) + h * 3600e3;
    return guess - tzOffsetMs(guess, tz);
  }
  async function schedule() {
    try {
      const td = window.__td; if (!td) return;
      const S = td.S(); if (S.settings && S.settings.notif === false) return;
      let perm = await LocalNotifications.checkPermissions();
      if (perm.display === 'prompt' || perm.display === 'prompt-with-rationale') perm = await LocalNotifications.requestPermissions();
      if (perm.display !== 'granted') return;
      const pend = await LocalNotifications.getPending();
      if (pend.notifications.length) await LocalNotifications.cancel({ notifications: pend.notifications });
      const [y0, m0, d0] = td.today().split('-').map(Number);
      const tz = S.loc.tz, now = Date.now(), list = [];
      let id = 1;
      for (let i = 0; i < 7; i++) {
        const dt = new Date(Date.UTC(y0, m0 - 1, d0 + i));
        const y = dt.getUTCFullYear(), m = dt.getUTCMonth() + 1, d = dt.getUTCDate();
        const key = y + '-' + String(m).padStart(2, '0') + '-' + String(d).padStart(2, '0');
        const t = td.ptimes(key);
        for (const p of td.SAL) {
          const at = atLocal(y, m, d, t[p], tz);
          if (at > now + 5000) list.push({ id: id++, title: NAMES[p], body: 'Il est l’heure de la prière. Qu’Allah l’accepte.', schedule: { at: new Date(at), allowWhileIdle: true } });
        }
      }
      if (list.length) await LocalNotifications.schedule({ notifications: list.slice(0, 60) });
    } catch (e) { console.warn('notif', e); }
  }
  N.schedule = schedule;

  // ---------- Widgets iOS (WidgetKit) ----------
  let lastWd = '';
  async function syncWidget() {
    try {
      if (platform !== 'ios') return;
      const td = window.__td; if (!td || !td.wd) return;
      const d = td.wd(); const key = JSON.stringify({ ...d, upd: 0 });
      if (key === lastWd) return; lastWd = key;
      await registerPlugin('TDWidget').update({ json: JSON.stringify(d) });
    } catch (e) { /* plugin absent : les widgets ne sont pas installés */ }
  }
  N.syncWidget = syncWidget;

  const boot = () => { initPurchases(); schedule(); syncWidget(); setInterval(syncWidget, 20000); };
  if (window.__td) boot(); else window.addEventListener('td-ready', boot, { once: true });
  App.addListener('appStateChange', (s) => { if (s.isActive) { schedule(); syncUser(); lastWd = ''; syncWidget(); } });
}
