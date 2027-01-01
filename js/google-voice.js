// Giọng đọc của Google (Gemini TTS) cho thầy giáo. Câu đã đọc được giữ lại trong máy để khỏi tốn lượt.
// Hết lượt hoặc lỗi thì trả null, tts.js tự quay về giọng có sẵn.
import { callModel, resting, rest, restAfter } from './gemini.js';
import { getSettings } from './settings.js';

const MODELS = ['gemini-3.8-flash-tts', 'gemini-3.8-flash-lite-tts'];
export const GOOGLE_VOICES = [['Charon', 'Google · Nam trầm'], ['Puck', 'Google · Nam tươi'], ['Sulafat', 'Google · Nữ ấm'], ['Kore', 'Google · Nữ rõ']];
const STORE = 'ttkk-giong-google';
const mem = new Map();

const bytes = (b64) => Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
function toBlob({ mimeType = '', data = '' }) {
  const raw = bytes(data);
  if (!/l16|pcm/i.test(mimeType)) return new Blob([raw], { type: mimeType || 'audio/wav' });
  const rate = Number(/rate=(\d+)/.exec(mimeType)?.[1]) || 24000, head = new DataView(new ArrayBuffer(44));
  const str = (at, s) => [...s].forEach((c, i) => head.setUint8(at + i, c.charCodeAt(0)));
  str(0, 'RIFF'); head.setUint32(4, 36 + raw.length, true); str(8, 'WAVEfmt '); head.setUint32(16, 16, true); head.setUint16(20, 1, true); head.setUint16(22, 1, true);
  head.setUint32(24, rate, true); head.setUint32(28, rate * 2, true); head.setUint16(32, 2, true); head.setUint16(34, 16, true); str(36, 'data'); head.setUint32(40, raw.length, true);
  return new Blob([head.buffer, raw], { type: 'audio/wav' });
}
const store = async () => { try { return await caches.open(STORE); } catch { return null; } };

export async function googleAudio(text, voice = getSettings().teacherVoice) {
  if (!GOOGLE_VOICES.some(([id]) => id === voice)) voice = GOOGLE_VOICES[0][0];
  const key = `${voice}::${text}`;
  if (mem.has(key)) return mem.get(key);
  const url = `https://giong.local/${encodeURIComponent(key)}`, box = await store();
  const keep = (blob) => { const u = URL.createObjectURL(blob); mem.set(key, u); return u; };
  const old = await box?.match(url).catch(() => null);
  if (old) return keep(await old.blob());
  for (const model of MODELS) {
    if (resting(model)) continue;
    try {
      const d = await callModel(model, { contents: [{ role: 'user', parts: [{ text }] }], generationConfig: { responseModalities: ['AUDIO'], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: voice } } } } }, { timeout: 8000 + text.length * 60 });
      const a = d?.candidates?.[0]?.content?.parts?.find((p) => p.inlineData)?.inlineData;
      if (!a?.data) continue;
      const blob = toBlob(a);
      box?.put(url, new Response(blob)).catch(() => { /* đầy bộ nhớ thì thôi */ });
      return keep(blob);
    } catch (e) { const ms = restAfter(e); if (ms) rest(model, ms); }
  }
  return null;
}
