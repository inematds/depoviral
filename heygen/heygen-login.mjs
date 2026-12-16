// Abre SÓ a janela de login do estúdio HeyGen na tela do Nei (DISPLAY=:10), no perfil do estúdio,
// espera ele entrar (até 15 min) e fecha, soltando o perfil para o estúdio. README §HeyGen.
// Uso: DISPLAY=:10 node heygen/heygen-login.mjs
import { chromium } from 'playwright';
import { homedir } from 'node:os';
import path from 'node:path';
import { abrirPerfil } from './heygen-perfil.mjs';

const PERFIL = path.join(homedir(), '.cache/inemaccbot/perfil-heygen');
const ctx = await abrirPerfil(chromium, PERFIL, {
  headless: false,
  args: ['--password-store=basic', '--no-first-run', '--no-default-browser-check'],
  viewport: null,
}, 'login à mão do Nei');
const pg = ctx.pages()[0] ?? await ctx.newPage();
await pg.goto('https://app.heygen.com/projects', { waitUntil: 'domcontentloaded' }).catch(() => {});
const ate = Date.now() + 15 * 60_000;
let ok = false;
while (Date.now() < ate) {
  await new Promise((r) => setTimeout(r, 5000));
  const u = pg.isClosed() ? '' : pg.url();
  if (!u) break;
  if (/app\.heygen\.com\/(projects|home|avatars|create)/.test(u) && !/login|signin/i.test(u)) {
    const logado = await pg.locator('text=/sign in with google|log in|entrar/i').count().catch(() => 1);
    if (!logado) { ok = true; await new Promise((r) => setTimeout(r, 8000)); break; }
  }
}
console.log(ok ? 'login: ok' : 'login: não confirmado');
await ctx.close();
