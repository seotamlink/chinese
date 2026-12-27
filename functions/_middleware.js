// Khóa toàn bộ web (Cloudflare Pages Functions). Vào được bằng một trong hai cách:
//   ALLOWED_IPS   — các IP được vào thẳng, cách nhau bằng dấu phẩy
//   SITE_PASSWORD — mật khẩu từ 12 ký tự
// Cả hai là biến bí mật trên Cloudflare, không nằm trong mã nguồn. Chưa đặt biến nào → chặn tất cả.
const COOKIE = '__Host-vao';
const DAYS = 30;
const MIN = 12;
const enc = new TextEncoder();
const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');

async function sign(secret, text) {
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, enc.encode(text)));
}
// So sánh hai chuỗi hex cùng độ dài mà không lộ vị trí sai qua thời gian xử lý
function same(a, b) {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
async function validSession(request, secret) {
  const m = (request.headers.get('Cookie') || '').match(/(?:^|;\s*)__Host-vao=(\d{1,16})\.([0-9a-f]{64})(?:;|$)/);
  return !!m && Number(m[1]) > Date.now() && same(m[2], await sign(secret, 'phien:' + m[1]));
}

const HEADERS = {
  'Content-Type': 'text/html; charset=utf-8',
  'Cache-Control': 'no-store',
  'X-Robots-Tag': 'noindex, nofollow',
  'X-Frame-Options': 'DENY',
  'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'",
};
function page(status, msg, form = true) {
  return new Response(`<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Trang riêng tư</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f5eee1;color:#1f1a16;font:16px/1.5 system-ui,sans-serif}main{width:min(320px,86vw)}h1{font-size:1.4rem;margin:0 0 12px}input,button{box-sizing:border-box;width:100%;font:inherit;padding:12px;border-radius:10px;border:1px solid #cdbb9f;margin-top:10px}button{background:#b8322a;border-color:#b8322a;color:#fff;font-weight:600;cursor:pointer}</style>
<main><h1>Trang riêng tư</h1><p>${msg}</p>${form ? '<form method="post" action="/__vao"><label>Mật khẩu<input type="password" name="password" autocomplete="current-password" required autofocus></label><button>Vào học</button></form>' : ''}</main></html>`, { status, headers: HEADERS });
}

// Sai mật khẩu quá nhiều thì khóa địa chỉ đó 15 phút (đếm trong KV nếu có gắn)
const TRIES = 8;
const tries = async (env, ip) => Number((await env.PROGRESS?.get(`sai:${ip}`)) || 0);

async function serve(next) {
  const res = await next();
  const out = new Response(res.body, res);
  out.headers.set('Cache-Control', 'private, no-cache');
  return out;
}

export async function onRequest({ request, env, next, data }) {
  data.auth = '';
  // CF-Connecting-IP do Cloudflare ghi, người truy cập không tự giả được
  const ip = request.headers.get('CF-Connecting-IP');
  const allowed = String(env.ALLOWED_IPS || '').split(',').map((x) => x.trim()).filter(Boolean);
  if (ip && allowed.includes(ip)) { data.auth = 'ip'; return serve(next); }
  const secret = env.SITE_PASSWORD;
  if (typeof secret !== 'string' || secret.length < MIN) return page(503, 'Web đang khóa.', false);
  const url = new URL(request.url);
  if (url.pathname === '/__vao' && request.method === 'POST') {
    const bad = await tries(env, ip);
    if (bad >= TRIES) return page(429, 'Sai quá nhiều lần. Đợi 15 phút rồi thử lại.', false);
    let given = '';
    try { given = String((await request.formData()).get('password') || ''); } catch { /* dữ liệu hỏng → coi như sai */ }
    if (!same(await sign('so-sanh', given), await sign('so-sanh', secret))) {
      await env.PROGRESS?.put(`sai:${ip}`, String(bad + 1), { expirationTtl: 900 });
      await new Promise((r) => setTimeout(r, 1000));
      return page(401, 'Mật khẩu chưa đúng. Thử lại nhé.');
    }
    const exp = String(Date.now() + DAYS * 864e5);
    return new Response(null, { status: 303, headers: { Location: '/', 'Cache-Control': 'no-store', 'Set-Cookie': `${COOKIE}=${exp}.${await sign(secret, 'phien:' + exp)}; Path=/; Max-Age=${DAYS * 86400}; HttpOnly; Secure; SameSite=Lax` } });
  }
  if (!(await validSession(request, secret))) return page(401, 'Nhập mật khẩu để vào học.');
  data.auth = 'password';
  return serve(next);
}
