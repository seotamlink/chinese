import { SHARED_AI_URL } from './config.js';
// Cài đặt người dùng (ttkk:settings).
import { load, save } from './storage.js';

const DEFAULTS = {
  geminiKey: '',
  geminiModel: 'auto', // tự chọn bản tốt nhất mà key cho phép
  teacherVoice: 'Charon', // giọng thầy AI của Google; 'may' = giọng có sẵn
  useNeuralTts: true, // ưu tiên giọng AI Neural tự nhiên (edge-tts qua server.py)
  ttsServerUrl: '', // trống = tự dùng cùng máy chủ /api/tts; hoặc dán http://127.0.0.1:8000
  neuralFemale: 'zh-CN-XiaoxiaoNeural',
  neuralMale: 'zh-CN-YunxiNeural',
  neuralNarrator: 'zh-CN-XiaoyiNeural',
  voiceFemale: '',
  voiceMale: '',
  voiceNarrator: '',
  voiceMix: true, // luyện nghe thì đổi giọng theo từng câu
  mixVoices: null, // null = mọi giọng tốt, hoặc danh sách voiceURI tự chọn
  rate: 0.9,
  showPinyin: true,
  theme: 'auto',
  level: '',
  pauseSeconds: 2,
  wordsPerDay: 8,
  restDay: 0,
};

let cache = null;
const listeners = new Set();

export function getSettings() {
  if (!cache) {
    cache = { ...DEFAULTS, ...(load('settings', {}) || {}) };
    if (cache.voiceFix !== 1) { // một lần: bỏ giọng máy kiểu cũ đã lưu, để web tự chọn giọng tốt
      for (const k of ['voiceFemale', 'voiceMale', 'voiceNarrator']) if (/(^|\.)(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b|google/i.test(cache[k])) cache[k] = '';
      cache.voiceFix = 1;
      save('settings', cache);
    }
  }
  return cache;
}

export function setSettings(patch) {
  cache = { ...getSettings(), ...patch };
  save('settings', cache);
  for (const fn of listeners) { try { fn(cache, patch); } catch { /* bỏ qua */ } }
  return cache;
}

export function onSettings(fn) { listeners.add(fn); return () => listeners.delete(fn); }

export const hasPersonalKey = () => !!(getSettings().geminiKey || '').trim();
export const hasKey = () => hasPersonalKey() || !!SHARED_AI_URL;
export { DEFAULTS as SETTINGS_DEFAULTS };
