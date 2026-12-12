// Copie l'app web (../index.html) dans www/ et compile le pont natif.
import { build } from 'esbuild';
import { mkdirSync, copyFileSync, existsSync } from 'node:fs';
mkdirSync('www', { recursive: true });
copyFileSync('../index.html', 'www/index.html');
for (const f of ['privacy.html', 'terms.html']) if (existsSync('../' + f)) copyFileSync('../' + f, 'www/' + f);
await build({ entryPoints: ['native/native.js'], bundle: true, format: 'iife', minify: true, outfile: 'www/native.js', target: 'es2020' });
console.log('www/ prêt');
