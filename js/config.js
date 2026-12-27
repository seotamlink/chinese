// Cấu hình chung của web.
// SHARED_AI_URL: địa chỉ máy trung gian AI (Cloudflare Worker) của chủ web.
// Khi có địa chỉ này, người dùng không cần tự dán key Gemini.
// Để trống ('') nếu chưa có máy trung gian.
// Bản này hỏi máy chủ lúc mở web (functions/api/ai.js), có key trên máy chủ thì tự bật.
export let SHARED_AI_URL = '';
export async function findSharedAI() {
  if (!/^https?:$/.test(location.protocol)) return;
  try {
    const r = await fetch('/api/ai', { headers: { 'X-TTKK': '1' }, cache: 'no-store', signal: AbortSignal.timeout(6000) });
    if (r.ok && /json/.test(r.headers.get('content-type') || '') && (await r.json()).ready) SHARED_AI_URL = '/api/ai';
  } catch { /* không có thì dùng key riêng */ }
}
