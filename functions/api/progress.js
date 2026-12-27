// Kho tiến độ học (Cloudflare KV, tên gắn: PROGRESS). Chỉ IP trong ALLOWED_IPS được đọc và ghi:
// vào web bằng mật khẩu cũng không mở được kho này.
//   GET              → { id, ids, at, data }    bản hiện tại (id rỗng = chưa có gì); ids = các lần ghi trước đó
//   GET ?days        → { days: [...] }          bản cuối của từng ngày đã học, giữ 30 ngày
//   GET ?day=ngày    → { id, ids, at, data }    một bản sao
//   PUT { id, data } → { id, at }               id phải là bản đang có, lệch thì 409 kèm bản mới để máy gộp lại
const KEY = 'current';
const MAX = 4e6;
const EMPTY = { id: '', ids: [], at: 0, data: null };
const json = (status, body) => new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
const dayOf = (t) => new Date(t + 8 * 36e5).toISOString().slice(0, 10); // ngày theo giờ Philippines

export async function onRequest({ request, env }) {
  const ip = request.headers.get('CF-Connecting-IP');
  const allowed = String(env.ALLOWED_IPS || '').split(',').map((x) => x.trim()).filter(Boolean);
  if (!ip || !allowed.includes(ip)) return json(403, { error: 'ip' });
  // Chặn trang web khác lén gọi bằng trình duyệt của bạn: tiêu đề riêng này buộc phải cùng địa chỉ
  if (request.headers.get('X-TTKK') !== '1') return json(403, { error: 'origin' });
  const kv = env.PROGRESS;
  if (!kv) return json(503, { error: 'no-store' });
  const url = new URL(request.url);

  if (request.method === 'GET') {
    if (url.searchParams.has('days')) return json(200, { days: (await kv.list({ prefix: 'day:' })).keys.map((k) => k.name.slice(4)).reverse() });
    const day = url.searchParams.get('day');
    if (day != null && !/^\d{4}-\d{2}-\d{2}$/.test(day)) return json(400, { error: 'day' });
    const v = await kv.get(day ? `day:${day}` : KEY, 'json');
    if (day && !v) return json(404, { error: 'day' });
    return json(200, v || EMPTY);
  }
  if (request.method !== 'PUT') return json(405, { error: 'method' });
  const text = await request.text();
  if (text.length > MAX) return json(413, { error: 'size' });
  let body;
  try { body = JSON.parse(text); } catch { return json(400, { error: 'json' }); }
  const d = body?.data;
  if (typeof body?.id !== 'string' || !d || typeof d !== 'object' || Array.isArray(d) || typeof d.progress !== 'object') return json(400, { error: 'shape' });
  if (/"geminiKey"/.test(text)) return json(400, { error: 'key' }); // API key không bao giờ được lưu ở đây
  const cur = await kv.get(KEY, 'json');
  if ((cur?.id || '') !== body.id) return json(409, cur || EMPTY);
  const now = Date.now();
  // Lần ghi đầu tiên trong ngày: giữ lại bản của hôm trước
  if (cur && dayOf(cur.at) !== dayOf(now)) await kv.put(`day:${dayOf(cur.at)}`, JSON.stringify(cur), { expirationTtl: 30 * 86400 });
  const id = crypto.randomUUID();
  const next = { id, ids: [...(cur?.ids || []), id].slice(-80), at: now, data: d };
  await kv.put(KEY, JSON.stringify(next));
  return json(200, { id, at: now });
}
