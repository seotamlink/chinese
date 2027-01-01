// Đọc tiếng Trung bằng giọng AI Neural tự nhiên (edge-tts qua /api/tts)
// và tự động dự phòng bằng speechSynthesis (lọc bỏ giọng robot), phân biệt giọng 男 / 女 / 旁白.
import { getSettings } from './settings.js';
import { fetchJSON } from './data.js';
import { dayKey } from './storage.js';
import { googleAudio } from './google-voice.js';

const synth = typeof window !== 'undefined' ? window.speechSynthesis : null;
export const ttsSupported = () => (typeof Audio !== 'undefined') || (!!synth && typeof SpeechSynthesisUtterance !== 'undefined');

// Trên máy tính chỉ dùng giọng AI, chưa bật thì phải bật mới nghe được. Điện thoại không chạy được máy đọc nên vẫn dùng giọng của máy.
const MOBILE = typeof navigator !== 'undefined' && (/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1));
export const aiOnly = () => typeof location !== 'undefined' && /^https?:$/.test(location.protocol) && !MOBILE;
const isNatural = (v) => /natural|neural/i.test(`${v.name} ${v.voiceURI}`); // giọng AI có sẵn trong Microsoft Edge
let askForVoice = null; // app.js gắn cửa sổ hướng dẫn vào đây
let quietUntil = 0; // vừa đóng cửa sổ thì không hiện lại ngay
export const onNeedVoice = (fn) => { askForVoice = fn; };
export async function aiVoiceReady(force = false) {
  return (await detectNeuralTts(force || !neuralReady)) || (await zhVoices()).length > 0;
}

// ---------- Giọng AI Neural (mã nguồn mở edge-tts qua server.py) ----------
export const NEURAL_VOICES = [
  { id: 'zh-CN-XiaoxiaoNeural', label: 'Hiểu Hiểu · Nữ Bắc Kinh (tự nhiên)', gender: 'f' },
  { id: 'zh-CN-XiaoyiNeural', label: 'Hiểu Nghệ · Nữ trẻ trung dịu dàng', gender: 'f' },
  { id: 'zh-CN-YunxiNeural', label: 'Vân Hi · Nam trẻ trung tự nhiên', gender: 'm' },
  { id: 'zh-CN-YunjianNeural', label: 'Vân Kiện · Nam trầm rõ ràng', gender: 'm' },
  { id: 'zh-CN-YunyangNeural', label: 'Vân Dương · Nam phát thanh chuẩn', gender: 'm' },
  { id: 'zh-CN-YunxiaNeural', label: 'Vân Hạ · Giọng bé trai', gender: 'm' },
];
const NEURAL_MIX_POOL = [
  'zh-CN-XiaoxiaoNeural',
  'zh-CN-YunxiNeural',
  'zh-CN-XiaoyiNeural',
  'zh-CN-YunjianNeural',
  'zh-CN-YunyangNeural',
];

let neuralProbe = null;
let neuralReady = false;
let neuralBase = '';
const blobCache = new Map();

function resolveTtsBase() {
  const custom = (getSettings().ttsServerUrl || '').trim().replace(/\/+$/, '');
  if (custom) return custom;
  return aiOnly() && !/^(localhost|127\.)/.test(location.hostname) ? 'http://127.0.0.1:8000' : '';
}

export async function detectNeuralTts(force = false) {
  const base = resolveTtsBase();
  if (!force && neuralProbe && base === neuralBase) return neuralProbe;
  neuralBase = base;
  if (!base && !/^https?:$/.test(location.protocol)) {
    neuralReady = false;
    neuralProbe = Promise.resolve(false);
    return neuralProbe;
  }
  neuralProbe = fetch(`${base}/api/tts/status`, { cache: 'no-store', signal: AbortSignal.timeout(2500) })
    .then((r) => (r.ok && /json/.test(r.headers.get('content-type') || '') ? r.json() : null))
    .then((d) => { neuralReady = !!(d && d.ready); return neuralReady; })
    .catch(() => { neuralReady = false; return false; });
  return neuralProbe;
}

export const neuralStatus = () => ({ ready: neuralReady, base: neuralBase });

function pickNeuralVoice(text, speaker, only) {
  if (typeof only === 'string' && only.startsWith('zh-')) return only;
  const s = getSettings();
  if (!speaker && s.voiceMix !== false) {
    let n = 7;
    for (const c of text + dayKey()) n = (n * 31 + c.codePointAt(0)) >>> 0;
    return NEURAL_MIX_POOL[n % NEURAL_MIX_POOL.length];
  }
  if (speaker === '男') return s.neuralMale || 'zh-CN-YunxiNeural';
  if (speaker === '旁白') return s.neuralNarrator || 'zh-CN-XiaoyiNeural';
  return s.neuralFemale || 'zh-CN-XiaoxiaoNeural';
}

function cleanTtsText(text) {
  return String(text || '')
    .replace(/……|\.\.\./g, '，')
    .replace(/\s*\/\s*/g, '，')
    .replace(/[—–]/g, '，')
    .trim();
}

async function fetchNeuralAudioUrl(text, voice) {
  const clean = cleanTtsText(text);
  const key = `${voice}::${clean}`;
  if (blobCache.has(key)) return blobCache.get(key);
  const base = resolveTtsBase();
  const url = `${base}/api/tts?voice=${encodeURIComponent(voice)}&text=${encodeURIComponent(clean)}`;
  const r = await fetch(url, { signal: AbortSignal.timeout(15000) });
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  const blob = await r.blob();
  const objUrl = URL.createObjectURL(blob);
  if (blobCache.size > 200) {
    const firstKey = blobCache.keys().next().value;
    URL.revokeObjectURL(blobCache.get(firstKey));
    blobCache.delete(firstKey);
  }
  blobCache.set(key, objUrl);
  return objUrl;
}

async function playNeural(text, { speaker, rate, token, voice: only } = {}) {
  const myToken = token ?? currentToken;
  const voice = pickNeuralVoice(text, speaker, only);
  const objUrl = await fetchNeuralAudioUrl(text, voice);
  if (myToken !== currentToken) return false;
  return playUrl(objUrl, { rate, token: myToken });
}
function playUrl(objUrl, { rate, token: myToken }) {
  return new Promise((resolve, reject) => {
    const a = new Audio(objUrl);
    clip = a;
    a.playbackRate = Math.max(0.5, Math.min(1.6, rate ?? (Number(getSettings().rate) || 0.9)));
    let done = false;
    // Loa bận hay âm thanh kẹt thì cũng phải đi tiếp
    let guard = setTimeout(() => finish(myToken === currentToken), 15000);
    a.onloadedmetadata = () => { if (Number.isFinite(a.duration)) { clearTimeout(guard); guard = setTimeout(() => finish(myToken === currentToken), 2500 + (a.duration * 1000) / a.playbackRate); } };
    const finish = (ok) => {
      if (done) return;
      done = true;
      clearTimeout(guard);
      if (clip === a) clip = null;
      resolve(ok);
    };
    a.onended = () => finish(myToken === currentToken);
    a.onpause = () => { if (!a.ended && myToken !== currentToken) finish(false); };
    a.onerror = () => { if (clip === a) clip = null; reject(new Error('Audio decode error')); };
    a.play().catch((err) => {
      if (clip === a) clip = null;
      if (myToken !== currentToken || err.name === 'AbortError') finish(false);
      else reject(err);
    });
  });
}

// Khởi động dò máy chủ Neural TTS ngay khi tải module
if (typeof window !== 'undefined') detectNeuralTts();

// ---------- Giọng máy trình duyệt (dự phòng khi không chạy server.py) ----------
let voicesP = null;
export function loadVoices() {
  if (!synth) return Promise.resolve([]);
  if (voicesP) return voicesP;
  voicesP = new Promise((resolve) => {
    const done = () => resolve(synth.getVoices() || []);
    const v = synth.getVoices();
    if (v && v.length) return resolve(v);
    let settled = false;
    synth.addEventListener?.('voiceschanged', () => { if (!settled) { settled = true; done(); } }, { once: true });
    setTimeout(() => { if (!settled) { settled = true; done(); } }, 1500);
  }).then((v) => { if (!v.length) voicesP = null; return v; });
  return voicesP;
}

const isZh = (v) => /^(zh|cmn)([-_](CN|Hans|SG))?/i.test(v.lang) && !/(HK|TW|yue)/i.test(v.lang);
const anyZh = (v) => /^(zh|cmn|yue)/i.test(v.lang);

// Giọng máy kiểu cũ của macOS và giọng Google trên mạng: nghe méo hoặc cứng, chỉ dùng khi không còn giọng nào khác
const POOR_RE = /^(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b|google/i;
export const isPoor = (v) => POOR_RE.test(v.name);
const FAV_F = [/xiaoxiao/i, /tingting|ting-ting/i, /yu-?shu/i];
const FAV_M = [/yunxi/i, /li-?mu/i];
const favorite = (list, favs) => { for (const re of favs) { const v = list.find((x) => re.test(x.name)); if (v) return v; } return null; };

export async function zhVoices() {
  const all = await loadVoices();
  const main = all.filter(isZh);
  const list = aiOnly() ? main.filter(isNatural) : main.length ? main : all.filter(anyZh);
  const good = list.filter((v) => !isPoor(v)).sort((a, b) => quality(b) - quality(a));
  return [...good, ...list.filter(isPoor)];
}
export const quality = (v) => { const s = `${v.name} ${v.voiceURI}`; return /premium|高级|natural|neural/i.test(s) ? 2 : /enhanced|增强|优化|cao cấp|nâng cao/i.test(s) ? 1 : 0; };

export async function mixPool() {
  const list = await zhVoices(), sel = getSettings().mixVoices;
  if (Array.isArray(sel)) { const own = list.filter((v) => sel.includes(v.voiceURI)); if (own.length) return own; }
  const good = list.filter((v) => !isPoor(v));
  const uniq = (good.length ? good : list.slice(0, 1)).filter((v, i, a) => a.findIndex((x) => x.name.replace(/\s*\(.*/, '') === v.name.replace(/\s*\(.*/, '')) === i);
  return uniq;
}

async function mixVoice(text) {
  const pool = await mixPool();
  let n = 7;
  for (const c of text + dayKey()) n = (n * 31 + c.codePointAt(0)) >>> 0;
  return pool.length ? { voice: pool[n % pool.length], pitch: 1 } : voiceFor('女');
}

const FEMALE_RE = /(female|woman|xiaoxiao|xiaoyi|xiaohan|xiaomo|xiaorui|xiaoshuang|xiaoxuan|xiaoyan|xiaozhen|huihui|yaoyao|tingting|ting-ting|meijia|sinji|lili|lisa|女)/i;
const MALE_RE = /(male|man|yunxi|yunyang|yunjian|yunye|yunze|yunfeng|yunhao|kangkang|li-mu|limu|男)/i;

function guessGender(v) {
  const n = v.name;
  if (/female/i.test(n)) return 'f';
  if (MALE_RE.test(n) && !/female/i.test(n)) return 'm';
  if (FEMALE_RE.test(n)) return 'f';
  return '?';
}

export async function voiceFor(speaker) {
  const s = getSettings();
  const list = await zhVoices();
  const byName = (name) => (name ? list.find((v) => v.voiceURI === name || v.name === name) : null);
  const good = list.some((v) => !isPoor(v)) ? list.filter((v) => !isPoor(v)) : list;
  const females = good.filter((v) => guessGender(v) === 'f');
  const males = good.filter((v) => guessGender(v) === 'm');
  const female = byName(s.voiceFemale) || favorite(good, FAV_F) || females.find((v) => /natural|online/i.test(v.name)) || females[0] || list[0] || null;
  const male = byName(s.voiceMale) || favorite(good, FAV_M) || males.find((v) => /natural|online/i.test(v.name)) || males[0] || good.find((v) => v !== female) || female;
  const narrator = byName(s.voiceNarrator) || favorite(good, [/yu-?shu/i]) || good.find((v) => v !== female && v !== male) || female;
  if (speaker === '男') return { voice: male, pitch: male === female ? 0.62 : 1 };
  if (speaker === '旁白') return { voice: narrator, pitch: 1 };
  return { voice: female, pitch: female === male ? 1.3 : 1.05 };
}

export async function hasZhVoice() {
  if (aiOnly()) return true; // chưa có giọng AI thì lúc đọc sẽ hiện hướng dẫn bật
  if (await detectNeuralTts()) return true;
  return (await zhVoices()).length > 0;
}

let currentToken = 0;
let clip = null;
export function stopSpeaking() {
  currentToken++;
  try { synth && synth.cancel(); } catch { /* bỏ qua */ }
  if (clip) { try { clip.pause(); } catch { /* bỏ qua */ } clip = null; }
}

// ---------- Giọng người thật thu sẵn (data/audio/tones.json, Audio-CMN, CC BY-SA 4.0) ----------
let clipsP = null;
export function loadClips() {
  clipsP = clipsP || fetchJSON('audio/tones.json').then((d) => d.clips || {}).catch(() => { clipsP = null; return {}; });
  return clipsP;
}

export async function sayHuman(text, { slow = false, speaker = '女' } = {}) {
  stopSpeaking();
  const token = currentToken;
  const src = (await loadClips())[text];
  if (token !== currentToken) return false;
  if (src) {
    clip = new Audio('data:audio/mpeg;base64,' + src);
    clip.playbackRate = slow ? 0.65 : 1;
    try { await clip.play(); return true; } catch (e) { if (token !== currentToken || e.name === 'AbortError') return false; }
  }
  return speak(text, { rate: slow ? 0.65 : undefined, speaker, token });
}

// Đọc một câu. Ưu tiên giọng AI Neural tự nhiên (edge-tts); dự phòng giọng trình duyệt.
// teacher: lời thầy AI, ưu tiên giọng Google chọn trong Cài đặt.
export async function speak(text, { speaker, rate, token, voice: only, teacher } = {}) {
  const clean = cleanTtsText(text);
  if (!clean) return false;
  const myToken = token ?? currentToken;
  const s = getSettings();
  const strict = aiOnly();
  const forceOsVoice = only && typeof only === 'object';

  if (teacher) {
    const url = await googleAudio(clean, typeof teacher === 'string' ? teacher : undefined).catch(() => null);
    if (myToken !== currentToken) return false;
    if (url) { try { return await playUrl(url, { rate, token: myToken }); } catch { if (myToken !== currentToken) return false; } }
  }

  if (!forceOsVoice) {
    let ok = await detectNeuralTts(strict && !neuralReady);
    if (!ok && strict && !(await zhVoices()).length) {
      if (myToken !== currentToken || !askForVoice || Date.now() < quietUntil) return false;
      ok = await askForVoice();
      if (!ok) { quietUntil = Date.now() + 15000; return false; }
    }
    if (myToken !== currentToken) return false;
    if (ok) {
      try {
        return await playNeural(clean, { speaker, rate, token: myToken, voice: only });
      } catch {
        if (myToken !== currentToken) return false;
        if (strict && !(await zhVoices()).length) { detectNeuralTts(true); throw new Error('Giọng AI chưa đọc được câu này. Thử lại nhé.'); }
      }
    }
  }

  if (!synth || typeof SpeechSynthesisUtterance === 'undefined') {
    throw new Error('Trình duyệt không hỗ trợ đọc văn bản và máy chủ giọng AI chưa bật.');
  }
  const { voice, pitch } = forceOsVoice ? { voice: only, pitch: 1 } : !speaker && s.voiceMix !== false ? await mixVoice(clean) : await voiceFor(speaker || '女');
  if (myToken !== currentToken) return false;
  return new Promise((resolve) => {
    const u = new SpeechSynthesisUtterance(clean);
    u.lang = (voice?.lang || 'zh-CN').replace('_', '-');
    if (voice) u.voice = voice;
    u.pitch = pitch;
    u.rate = rate ?? (Number(s.rate) || 0.9);
    let finished = false;
    const end = (ok) => { if (!finished) { finished = true; clearTimeout(guard); resolve(ok); } };
    const guard = setTimeout(() => end(true), 1500 + clean.length * 450 / Math.max(0.3, u.rate));
    u.onend = () => end(true);
    u.onerror = (e) => end(e.error === 'interrupted' || e.error === 'canceled' ? false : true);
    try { synth.speak(u); } catch { end(false); }
  });
}

// Cả lời thầy (tiếng Việt lẫn tiếng Trung) bằng một giọng Google, mỗi lượt chỉ tốn một lần gọi.
// Trả null khi giọng Google không dùng được để nơi gọi tự đọc cách khác.
export async function speakTeacher(text) {
  const token = currentToken;
  const url = await googleAudio(String(text).replace(/\s+/g, ' ').trim()).catch(() => null);
  if (token !== currentToken) return false;
  if (!url) return null;
  try { return await playUrl(url, { rate: 1, token }); } catch { return token === currentToken ? null : false; }
}

const wait = (ms) => new Promise((r) => setTimeout(r, ms));

export function playAudio(audio, { repeat, pause, rate, onLine, onRound } = {}) {
  stopSpeaking();
  const token = currentToken;
  const rounds = repeat ?? audio?.repeat ?? 1;
  const gap = (pause ?? Number(getSettings().pauseSeconds ?? 2)) * 1000;
  const lines = audio?.lines || [];
  const promise = (async () => {
    for (let r = 0; r < rounds; r++) {
      if (token !== currentToken) return false;
      onRound && onRound(r + 1, rounds);
      for (let i = 0; i < lines.length; i++) {
        if (token !== currentToken) return false;
        onLine && onLine(i, lines[i]);
        const ok = await speak(lines[i].text, { speaker: lines[i].speaker, rate, token });
        if (!ok && token !== currentToken) return false;
        if (i < lines.length - 1) await wait(350);
      }
      if (r < rounds - 1) await wait(gap);
    }
    return token === currentToken;
  })();
  return { promise, cancel: stopSpeaking };
}

export async function speakVi(text) {
  if (!synth || !text) return false;
  const token = currentToken;
  const v = (await loadVoices()).find((x) => /^vi\b/i.test(x.lang || ''));
  if (!v || token !== currentToken) return false;
  return new Promise((resolve) => {
    const u = new SpeechSynthesisUtterance(text);
    u.voice = v; u.lang = v.lang; u.rate = 1.05;
    let done = false;
    const end = (ok) => { if (!done) { done = true; clearTimeout(guard); resolve(ok && token === currentToken); } };
    const guard = setTimeout(() => end(true), 2000 + text.length * 160);
    u.onend = () => end(true);
    u.onerror = () => end(false);
    try { synth.speak(u); } catch { end(false); }
  });
}
