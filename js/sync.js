// Lưu tiến độ lên máy chủ và gộp giữa các máy. Học vẫn chạy trên bản trong máy, mất mạng không sao.
// Không bao giờ gửi API key và giọng đọc: hai thứ này riêng cho từng máy.
import { load, save, onSave } from './storage.js';
import { getSettings, setSettings } from './settings.js';
import { merge3, equal } from './merge.js';

const URL_ = '/api/progress';
const LISTS = ['shadowing:user']; // bài shadowing tự thêm
const PREFS = ['level', 'wordsPerDay', 'restDay'];
const usable = typeof location !== 'undefined' && location.protocol === 'https:' || /^(localhost|127\.)/.test(globalThis.location?.hostname || '');

let state = { status: usable ? 'wait' : 'off', at: 0 };
const subs = new Set();
export const syncState = () => state;
export function onSync(fn) { subs.add(fn); return () => subs.delete(fn); }
const set = (status, extra = {}) => { state = { ...state, status, ...extra }; for (const fn of subs) fn(state); };

const clone = (x) => (x === undefined ? undefined : JSON.parse(JSON.stringify(x)));
function local() {
  const s = getSettings();
  const d = { progress: load('progress', {}) || {}, prefs: Object.fromEntries(PREFS.map((k) => [k, s[k]])) };
  for (const k of LISTS) { const v = load(k, null); if (v) d[k] = v; }
  return clone(d);
}
function write(d) {
  quiet = true;
  try {
    save('progress', d.progress || {});
    for (const k of LISTS) if (d[k]) save(k, d[k]);
    const s = getSettings(), patch = {};
    for (const k of PREFS) if (d.prefs?.[k] != null && d.prefs[k] !== '' && d.prefs[k] !== s[k]) patch[k] = d.prefs[k];
    if (Object.keys(patch).length) setSettings(patch);
  } finally { quiet = false; }
}
function combine(base, mine, theirs) {
  const out = { progress: merge3(base?.progress, mine.progress, theirs.progress) || {}, prefs: merge3(base?.prefs, mine.prefs, theirs.prefs) };
  // Máy mới tinh chưa từng đồng bộ thì theo cài đặt đã lưu trên máy chủ
  if (!base && theirs.prefs) out.prefs = { ...mine.prefs, ...theirs.prefs };
  for (const k of LISTS) { const v = merge3(base?.[k], mine[k], theirs[k]); if (v !== undefined) out[k] = v; }
  return out;
}

async function call(method, body, query = '', timeout = 15000) {
  const ac = new AbortController(); const t = setTimeout(() => ac.abort(), timeout);
  try {
    const r = await fetch(URL_ + query, { method, headers: { 'X-TTKK': '1', ...(body ? { 'Content-Type': 'application/json' } : {}) }, body: body ? JSON.stringify(body) : undefined, signal: ac.signal, cache: 'no-store' });
    if (!/json/.test(r.headers.get('content-type') || '')) throw Object.assign(new Error('Không có kho lưu.'), { off: r.status === 404 || r.status === 405 || r.status === 501 });
    return { status: r.status, body: await r.json() };
  } finally { clearTimeout(t); }
}

let quiet = false, busy = null, timer = 0, dirty = false, lastPull = 0;
// Lấy bản trên máy chủ, gộp với bản trong máy, ghi lại nếu có gì khác. Trả về true nếu bản trong máy vừa đổi.
export function syncNow() {
  if (state.status === 'off') return Promise.resolve(false);
  busy = busy || run().finally(() => { busy = null; if (dirty) later(); });
  return busy;
}
async function run() {
  clearTimeout(timer); dirty = false; set('busy');
  let changed = false;
  try {
    let r = await call('GET');
    for (let n = 0; n < 4; n++) {
      if (r.status === 503) { set('off'); return false; }
      if (r.status !== 200 && r.status !== 409) throw new Error(r.status === 403 ? 'Máy này không có quyền vào kho lưu.' : `Máy chủ báo lỗi ${r.status}.`);
      // Chỉ tin bản gốc khi máy chủ có ghi nhận lần đồng bộ đó. Bản cũ trong bộ đệm hoặc hai máy ghi chéo
      // thì gộp kiểu cộng dồn, không xóa gì, để không mất bài đã học.
      const srv = r.body, mem = load('sync', null), base = mem && (srv.ids || []).includes(mem.id) ? mem.base : undefined, mine = local();
      const out = srv.data ? combine(base, mine, srv.data) : mine;
      if (!equal(out, mine)) { write(out); changed = true; }
      if (srv.data && equal(out, srv.data)) { save('sync', { id: srv.id, base: out }); lastPull = Date.now(); set('ok', { at: Date.now(), saved: srv.at }); return changed; }
      r = await call('PUT', { id: srv.id, data: out });
      if (r.status === 200) { save('sync', { id: r.body.id, base: out }); lastPull = Date.now(); set('ok', { at: Date.now(), saved: r.body.at }); return changed; }
    }
    throw new Error('Hai máy đang ghi cùng lúc, sẽ thử lại.');
  } catch (e) {
    if (e.off) { set('off'); return changed; }
    set('err', { msg: e.name === 'AbortError' || e instanceof TypeError ? 'Chưa kết nối được máy chủ.' : e.message });
    later(60000);
    return changed;
  } finally { if (changed) for (const fn of applied) fn(); }
}
const applied = new Set();
export function onRemote(fn) { applied.add(fn); }

function later(ms = 6000) { if (state.status === 'off') return; clearTimeout(timer); timer = setTimeout(syncNow, ms); }

// Gọi một lần lúc mở web: chờ tối đa vài giây để lấy bài từ máy kia rồi mới soạn bài hôm nay
export async function startSync(wait = 3500) {
  if (!usable) return;
  onSave((k) => { if (quiet || !(k === 'progress' || k === 'settings' || LISTS.includes(k))) return; dirty = true; if (!busy) later(); });
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') { if (dirty) syncNow(); } else if (Date.now() - lastPull > 20000) syncNow();
  });
  addEventListener('online', () => syncNow());
  await Promise.race([syncNow(), new Promise((r) => setTimeout(r, wait))]);
}

export const listBackups = async () => (await call('GET', null, '?days')).body.days || [];
export async function restoreBackup(day) {
  const r = await call('GET', null, `?day=${encodeURIComponent(day)}`);
  if (r.status !== 200 || !r.body.data) throw new Error('Không lấy được bản này.');
  write(r.body.data); dirty = true;
  await syncNow();
}
