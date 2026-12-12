#!/usr/bin/env bash
# À lancer UNE FOIS après `npx cap add ios` et/ou `npx cap add android`.
# Ajoute les permissions et textes exigés par Apple et Google.
set -e
cd "$(dirname "$0")/.."

if [ -f android/app/src/main/AndroidManifest.xml ]; then
  M=android/app/src/main/AndroidManifest.xml
  for p in CAMERA POST_NOTIFICATIONS; do
    grep -q "android.permission.$p" $M || sed -i "s#<uses-permission android:name=\"android.permission.INTERNET\" />#&\n    <uses-permission android:name=\"android.permission.$p\" />#" $M
  done
  grep -q 'android.hardware.camera' $M || sed -i "s#<uses-permission android:name=\"android.permission.INTERNET\" />#&\n    <uses-feature android:name=\"android.hardware.camera\" android:required=\"false\" />#" $M
  echo "Android : permissions ajoutées"
fi

if [ -f ios/App/App/Info.plist ]; then
  P=ios/App/App/Info.plist
  set_s() { /usr/libexec/PlistBuddy -c "Delete :$1" $P 2>/dev/null || true; /usr/libexec/PlistBuddy -c "Add :$1 string $2" $P; }
  set_s NSCameraUsageDescription "Tracker Deen utilise l'appareil photo uniquement quand tu choisis de prendre en photo ton tapis de prière ou ton compteur de dhikr, pour valider ton action."
  set_s NSPhotoLibraryUsageDescription "Tracker Deen peut utiliser une photo de ta galerie comme preuve d'une action, seulement quand tu la choisis."
  set_s NSLocationWhenInUseUsageDescription "Ta position sert uniquement à calculer les heures de prière de ta ville."
  /usr/libexec/PlistBuddy -c "Delete :ITSAppUsesNonExemptEncryption" $P 2>/dev/null || true
  /usr/libexec/PlistBuddy -c "Add :ITSAppUsesNonExemptEncryption bool false" $P
  echo "iOS : Info.plist mis à jour"
fi
