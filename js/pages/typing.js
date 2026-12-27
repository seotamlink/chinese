// Tập gõ: gõ pinyin không dấu rồi chọn đúng chữ, như bộ gõ thật trên máy và điện thoại.
// Có bộ gõ nhỏ trong trang; ai đã cài bộ gõ tiếng Trung thì gõ thẳng chữ Hán vào ô cũng được.
import { h, clear, pageHead, icon, shuffle, emptyState, toast } from '../ui.js';
import { getVocab, getExtra, getSentences, getCharacters, levelKey } from '../data.js';
import { getProgress, updateProgress, pushLimited } from '../storage.js';
import { vocabState } from '../srs.js';
import { speak, stopSpeaking, hasZhVoice } from '../tts.js';
import { lcsAlign } from '../compare.js';
import { today, planPool, planIds, pickSentences, completeTask, PASS } from '../plan.js';
import { parsePinyin } from './ai-check.js';
import { levelName, dataProblem } from './common.js';

const HAN = /[㐀-鿿]/;
const core = (s) => [...String(s || '')].filter((c) => HAN.test(c));
const key = (p) => parsePinyin(p).letters;
const MAX = 9;

// Bảng tra pinyin → chữ. Từ hay gặp đứng trước vì dữ liệu đã xếp theo độ thông dụng.
export function buildDict(words, chars, sentences) {
  const d = new Map();
  const add = (p, zh) => { const k = key(p); if (!k || !zh) return; const a = d.get(k) || []; if (!a.includes(zh)) a.push(zh); d.set(k, a); };
  for (const w of words) add(w.pinyin, core(w.hanzi).join(''));
  for (const s of sentences) for (const [zh, py] of s.t) add(py, zh);
  for (const c of chars) for (const p of String(c.pinyin || '').split(/[\/,，、\s]+/)) add(p, c.hanzi);
  return d;
}
// Khớp trọn trước, sau đó gợi ý từ bắt đầu bằng phần đang gõ
export function lookup(dict, typed) {
  const k = key(typed);
  if (!k) return [];
  const out = [...(dict.get(k) || [])];
  if (out.length < MAX) for (const [p, a] of dict) { if (p !== k && p.startsWith(k)) for (const z of a) if (!out.includes(z)) out.push(z); if (out.length >= MAX * 3) break; }
  return out;
}

export async function render(root, params, ctx) {
  const lv = ctx.level;
  const plan = new URLSearchParams(location.hash.split('?')[1] || '').get('src') === 'plan' ? today() : null;
  const dic = params.mode === 'dictation';
  root.append(dic ? pageHead('Nghe', '听写', `Nghe chép chính tả · ${levelName(ctx, lv)}`, 'Nghe cả câu, rồi gõ lại đúng những gì nghe được. Nghe lại bao nhiêu lần cũng được.') : pageHead('Viết và gõ', '打字', `Tập gõ · ${levelName(ctx, lv)}`, 'Gõ pinyin không cần dấu, rồi chọn đúng chữ. Đây là cách nhắn tin và làm bài thi trên máy.'));
  const upto = ctx.levels.slice(0, Math.max(4, ctx.levels.findIndex((l) => levelKey(l) === String(lv)) + 1)).filter((l) => levelKey(l) !== '7-9');
  let words, dictWords, chars, sents, voice;
  try {
    [words, dictWords, chars, sents, voice] = await Promise.all([
      getVocab(lv),
      Promise.all(upto.map(async (l) => [...await getVocab(levelKey(l)), ...await getExtra(levelKey(l))])).then((x) => x.flat()),
      Promise.all(upto.map((l) => getCharacters(levelKey(l)).catch(() => []))).then((x) => x.flat()),
      getSentences(lv).catch(() => []), hasZhVoice().catch(() => false)]);
  } catch (e) { root.append(dataProblem(e, 'Từ vựng')); return; }
  if (!ctx.isCurrent()) return;
  const st = vocabState();
  const learned = words.filter((w) => st[w.id]?.reviews || st[w.id]?.known);
  const pool = plan ? planPool(dictWords) : learned.length >= 4 ? learned : words.slice(0, 10);
  const ws = (plan ? pool : shuffle(pool)).slice(0, 10).map((w) => ({ type: 'word', zh: w.hanzi, py: w.pinyin, vi: w.meaning_vi, target: core(w.hanzi) }));
  const ss = pickSentences(sents, plan ? planIds(plan) : learned.map((w) => w.id), lv, 4, st).map((s) => ({ type: 'sentence', zh: s.zh, py: s.py, vi: s.vi, target: core(s.zh) }));
  if (dic && !voice) { root.append(h('div', { class: 'card' }, emptyState('听', 'Máy chưa có giọng đọc tiếng Trung nên chưa nghe chép được.'), h('a', { class: 'btn', href: '#/settings' }, 'Xem cách cài giọng'))); return; }
  const items = dic ? pickSentences(sents.filter((s) => core(s.zh).length <= 12), plan ? planIds(plan) : learned.map((w) => w.id), lv, 8, st).map((s) => ({ type: 'sentence', zh: s.zh, py: s.py, vi: s.vi, target: core(s.zh) })) : [...ws, ...ss];
  if (!items.length) { root.append(emptyState('打', 'Chưa có từ để tập gõ.')); return; }
  return session(root, items, buildDict(dictWords, chars, sents), { lv, voice, plan: !!plan, ctx, dic });
}

function session(root, items, dict, { lv, voice, plan, ctx, dic }) {
  const queue = items.map((it) => ({ it, first: true }));
  let i = 0, right = 0, text = '', buf = '', page = 0, shown = false, result = null, typedChars = 0, ms = 0, t0 = 0;
  const stage = h('div', { class: 'card', style: { maxWidth: '720px' } });
  root.append(stage);
  const say = (rate) => { if (!voice) return; stopSpeaking(); speak(queue[i].it.zh, { rate }).catch((e) => toast(e.message, 'err')); };
  const inp = h('input', { class: 'input', type: 'text', autocomplete: 'off', autocapitalize: 'off', autocorrect: 'off', spellcheck: false, 'aria-label': 'Gõ pinyin', placeholder: 'Gõ pinyin, ví dụ: nihao', style: { fontSize: '1.15rem' } });
  const line = h('div', { class: 'zh', 'aria-live': 'polite', style: { minHeight: '2.4em', fontSize: '1.7rem', padding: '8px 12px', border: '1.5px dashed var(--line-2)', borderRadius: '12px', margin: '12px 0' } });
  const cands = h('div', { class: 'choices', style: { minHeight: '56px', margin: '12px 0' } });

  const load = () => {
    text = ''; buf = ''; page = 0; result = null; t0 = 0;
    shown = queue[i].it.type === 'word'; // từ đơn cho xem pinyin, câu thì tự nhớ
    draw(); if (dic || queue[i].it.type === 'word') say();
  };
  const list = () => lookup(dict, buf);
  const drawIme = () => {
    clear(line).append(text || h('span', { class: 'small muted' }, 'Chữ bạn chọn hiện ở đây'));
    const all = list(); const cur = all.slice(page * MAX, page * MAX + MAX);
    clear(cands).append(...cur.map((z, k) => h('button', { class: 'choice', onclick: () => { commit(z); inp.focus(); } }, h('span', { class: 'k' }, k + 1), h('span', { class: 'zh', style: { fontSize: '1.25rem' } }, z))),
      all.length > (page + 1) * MAX ? h('button', { class: 'btn sm ghost', onclick: () => { page++; drawIme(); inp.focus(); } }, 'Thêm chữ') : null,
      buf && !all.length ? h('span', { class: 'small muted' }, 'Không có chữ nào đọc như vậy. Thử gõ từng từ một, chữ ü thì gõ v.') : null);
  };
  const commit = (z) => {
    if (result) return;
    text += z; buf = ''; page = 0; inp.value = '';
    drawIme();
    if (core(text).length >= queue[i].it.target.length) check();
  };
  const check = () => {
    if (result) return;
    if (!text) { toast('Hãy gõ rồi chọn chữ trước đã.'); return; }
    const T = queue[i].it.target, G = core(text);
    // Nghe thì không phân biệt được 他 她 它
    const same = (a) => (dic ? a.join('').replace(/[她它]/g, '他') : a.join(''));
    const ok = same(T) === same(G);
    if (t0) { ms += Date.now() - t0; typedChars += G.length; }
    finishItem(ok, lcsAlign(same(T), same(G)).matched);
  };
  const finishItem = (ok, marks) => {
    result = { ok, marks };
    if (ok) { if (queue[i].first) right++; } else queue.push({ it: queue[i].it, first: false });
    draw(); say();
  };
  const next = () => { i++; if (i >= queue.length) return finish(); load(); };
  const draw = () => {
    const { it, first } = queue[i];
    clear(stage).append(
      h('div', { class: 'progress', style: { marginBottom: '14px' } }, h('i', { style: { width: `${(100 * i) / queue.length}%` } })),
      h('div', { class: 'small muted' }, first ? `${it.type === 'word' ? 'Từ' : 'Câu'} · ${i + 1}/${items.length}` : 'Gõ lại phần đã sai'),
      h('h2', { style: { margin: '6px 0' } }, dic && !shown && !result ? 'Bạn nghe thấy gì?' : it.vi),
      h('div', { class: 'row' }, shown || result ? h('span', { style: { color: 'var(--red)', fontSize: '1.1rem' } }, it.py) : h('button', { class: 'btn sm ghost', onclick: () => { shown = true; draw(); } }, dic ? 'Khó quá, xem gợi ý' : 'Quên rồi, xem pinyin'),
        voice ? h('button', { class: 'btn sm', onclick: () => { say(); inp.focus(); } }, icon('speaker'), ' Nghe') : null,
        voice && dic ? h('button', { class: 'btn sm', onclick: () => { say(0.55); inp.focus(); } }, 'Nghe chậm') : null));
    if (!result) {
      stage.append(line, inp, cands, h('div', { class: 'row' }, h('button', { class: 'btn primary', onclick: check }, 'Kiểm tra'), h('button', { class: 'btn', onclick: () => { back(); inp.focus(); } }, 'Xóa chữ cuối'), h('button', { class: 'btn ghost', onclick: () => finishItem(false, it.target.map(() => true)) }, 'Chưa biết, xem đáp án')),
        h('p', { class: 'small muted', style: { marginTop: '12px' } }, 'Phím 1-9 chọn chữ, phím cách chọn chữ đầu tiên. Gõ liền cả từ như nihao, zhongwen; câu thì gõ từng từ.'));
      drawIme(); setTimeout(() => inp.focus({ preventScroll: true }), 0);
      return;
    }
    stage.append(
      h('div', { class: `notice ${result.ok ? 'ok' : 'err'}`, role: 'status', style: { margin: '14px 0' } }, h('div', null, h('strong', null, result.ok ? 'Đúng' : 'Chưa đúng'), !result.ok && text ? h('div', { class: 'small' }, 'Bạn chọn: ', h('span', { class: 'zh' }, text)) : null)),
      h('div', { class: 'zh', style: { fontSize: '1.9rem', textAlign: 'center', margin: '10px 0' } }, it.target.map((c, k) => h('span', { style: result.marks[k] ? null : { color: 'var(--wrong)', textDecoration: 'underline' } }, c))),
      h('button', { class: 'btn primary', onclick: next }, i + 1 < queue.length ? 'Tiếp' : 'Xem kết quả'));
  };
  const back = () => { text = [...text].slice(0, -1).join(''); drawIme(); };
  const onInput = (e) => {
    if (e.isComposing) return; // đang dùng bộ gõ của máy, chờ chọn xong chữ
    if (!t0) t0 = Date.now();
    const v = inp.value;
    if (HAN.test(v)) { commit(core(v).join('')); return; }
    buf = v; page = 0; drawIme();
  };
  inp.addEventListener('input', onInput);
  inp.addEventListener('compositionend', () => setTimeout(() => { if (HAN.test(inp.value)) commit(core(inp.value).join('')); }, 0));
  inp.addEventListener('keydown', (e) => {
    if (e.isComposing) return;
    const cur = list().slice(page * MAX, page * MAX + MAX);
    if (/^[1-9]$/.test(e.key) && buf) { e.preventDefault(); if (cur[e.key - 1]) commit(cur[e.key - 1]); }
    else if (e.key === ' ' && buf) { e.preventDefault(); if (cur[0]) commit(cur[0]); }
    else if (e.key === 'Backspace' && !inp.value) { e.preventDefault(); back(); }
    else if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); if (buf && cur[0]) commit(cur[0]); else check(); }
  });
  const onKey = (e) => { if (e.key === 'Enter' && result && i < queue.length && !e.target.matches('button,a,input,select')) { e.preventDefault(); next(); } };
  document.addEventListener('keydown', onKey);
  const finish = () => {
    const score = Math.round((100 * right) / items.length);
    const cpm = ms > 0 ? Math.round(typedChars / (ms / 60000)) : 0;
    updateProgress((p) => { p.typing = Array.isArray(p.typing) ? p.typing : []; pushLimited(p.typing, { date: new Date().toISOString(), level: String(lv), score, cpm, mode: dic ? 'dictation' : 'typing' }, 100); });
    const prev = getProgress().typing.slice(1).find((x) => (x.mode === 'dictation') === !!dic);
    if (plan) completeTask('write', { score });
    clear(stage).append(h('div', { class: 'result-hero' }, h('div', { class: 'score' }, score, h('small', null, '%')),
      h('p', null, `Đúng ngay lần đầu ${right}/${items.length}.`, cpm ? ` Tốc độ ${cpm} chữ mỗi phút${prev?.cpm ? `, lần trước ${prev.cpm}` : ''}.` : ''),
      score < PASS ? h('p', { class: 'muted' }, dic ? 'Câu nào sai thì bấm Nghe chậm, vừa nghe vừa nhìn chữ một lần, rồi làm lại.' : 'Hay nhầm nhất là các chữ cùng âm, như 他 她 它 hay 在 再. Nhìn nghĩa trước rồi hãy chọn.') : null,
      h('div', { class: 'row', style: { justifyContent: 'center' } }, plan ? h('a', { class: 'btn primary', href: '#/today' }, 'Về bài hôm nay') : null, h('button', { class: 'btn', onclick: () => ctx.navigate(location.hash) }, dic ? 'Nghe lượt khác' : 'Gõ lượt khác'))));
  };
  load();
  return () => { document.removeEventListener('keydown', onKey); stopSpeaking(); };
}
