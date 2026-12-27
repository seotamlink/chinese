// Chuyển câu hỏi AI tới Google Gemini bằng key đặt trên máy chủ (biến bí mật GEMINI_API_KEY).
// Lớp khóa ở _middleware.js đã chặn người lạ trước khi tới đây. Trình duyệt không bao giờ nhìn thấy key.
//   GET → { ready }   POST { model, body } → nguyên văn trả lời của Gemini
const MAX = 12e6; // đủ cho một ảnh chụp vở
const json = (status, body) => new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
const fail = (status, message, code = 'ERROR') => json(status, { error: { status: code, message } });

export async function onRequest({ request, env, data }) {
  if (!data?.auth) return fail(403, 'Chưa vào web.');
  if (request.headers.get('X-TTKK') !== '1') return fail(403, 'Yêu cầu không hợp lệ.');
  const key = String(env.GEMINI_API_KEY || '').trim();
  if (request.method === 'GET') return json(200, { ready: !!key });
  if (request.method !== 'POST') return fail(405, 'Không hỗ trợ.');
  if (!key) return fail(503, 'Máy chủ chưa có key AI.', 'NO_KEY');
  const text = await request.text();
  if (text.length > MAX) return fail(413, 'Nội dung gửi lên quá lớn.');
  let q;
  try { q = JSON.parse(text); } catch { return fail(400, 'Dữ liệu hỏng.'); }
  if (!/^gemini-[a-z0-9.-]{1,60}$/i.test(q?.model || '') || !Array.isArray(q?.body?.contents)) return fail(400, 'Thiếu model hoặc nội dung.');
  const { contents, generationConfig, systemInstruction } = q.body;
  let r;
  try {
    r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(q.model)}:generateContent`, { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key }, body: JSON.stringify({ contents, generationConfig, systemInstruction }), signal: AbortSignal.timeout(60000) });
  } catch { return fail(504, 'Gemini không trả lời.'); }
  return new Response(r.body, { status: r.status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
}
