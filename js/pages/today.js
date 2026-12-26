// Hôm nay học gì: danh sách việc theo lịch 1h30 và các bước học trong bài.
import { h, clear, pageHead, notice, toast, icon, emptyState } from '../ui.js';
import { getVocab, getExtra, getSentences, getCharacters, levelKey } from '../data.js';
import { getProgress, dayKey } from '../storage.js';
import { setSettings } from '../settings.js';
import { review, vocabState, nextIntervalLabel } from '../srs.js';
import { speak, stopSpeaking, hasZhVoice } from '../tts.js';
import { startRecognition, recognitionSupported } from '../speech.js';
import { markChars, matchRatio } from '../compare.js';
import { ensureDay, tasksFor, completeTask, undoTask, planIds, pickSentences, forecast, PASS } from '../plan.js';
import { makePractice } from './writing-chars.js';
import { levelName, dataProblem } from './common.js';

const DAY_VI = ['Chủ nhật', 'Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy'];

// Mọi từ của các cấp đến cấp đang học, kể cả từ ngoài đề cương đã lỡ học
async function poolUpTo(ctx) {
  const ls = ctx.levels.slice(0, ctx.levels.findIndex((l) => levelKey(l) === String(ctx.level)) + 1).filter((l) => levelKey(l) !== '7-9' || String(ctx.level) === '7-9');
  return (await Promise.all(ls.map(async (l) => [...await getVocab(levelKey(l)), ...await getExtra(levelKey(l))]))).flat();
}
const dueWords = (all) => { const st = vocabState(); const now = Date.now(); return all.filter((w) => st[w.id]?.reviews && st[w.id].due <= now).sort((a, b) => st[a.id].due - st[b.id].due); };

export async function render(root, params, ctx) {
  let words, all;
  try { [words, all] = await Promise.all([getVocab(ctx.level), poolUpTo(ctx)]); } catch (e) { root.append(dataProblem(e, 'Từ vựng')); return; }
  if (!ctx.isCurrent()) return;
  const day = ensureDay(ctx.level, words);
  const step = { new: learn, review: reviewDue, shadow, write }[params.step];
  if (step) return step(root, { day, words, all, ctx });
  if (params.step) { ctx.navigate('#/today'); return; }
  return overview(root, { day, words, all, ctx });
}

// ---------- Trang chính ----------
function overview(root, { day, words, all, ctx }) {
  const due = dueWords(all).length;
  const tasks = tasksFor(day, { due });
  const isDone = (t) => !!day.tasks[t.key];
  const left = tasks.filter((t) => !isDone(t));
  const total = tasks.reduce((s, t) => s + t.min, 0);
  const now = new Date();
  const lvName = levelName(ctx, day.level);
  const topic = words.find((w) => w.id === day.words[0])?.topic;
  root.append(pageHead('Hôm nay', '今天', `${DAY_VI[now.getDay()]}, buổi học thứ ${day.n}`, day.rest ? 'Hôm nay không học từ mới. Ôn lại cả tuần rồi làm một bài kiểm tra.' : `${lvName}${topic ? ` · ${topic}` : ''} · khoảng ${total} phút`));

  const next = left[0];
  root.append(h('div', { class: 'card' },
    h('div', { class: 'row between' }, h('strong', null, left.length ? `Xong ${tasks.length - left.length}/${tasks.length} việc` : 'Xong bài hôm nay rồi'), left.length ? h('span', { class: 'small muted' }, `còn khoảng ${left.reduce((s, t) => s + t.min, 0)} phút`) : null),
    h('div', { class: 'progress', style: { margin: '12px 0 16px' } }, h('i', { style: { width: `${tasks.length ? (100 * (tasks.length - left.length)) / tasks.length : 0}%` } })),
    next ? h('a', { class: 'btn primary lg', href: next.href }, `${tasks.length === left.length ? 'Bắt đầu' : 'Học tiếp'}: ${next.title}`) : h('p', { style: { margin: 0 } }, 'Mai mở lại trang này, bài mới sẽ có sẵn. Còn sức thì luyện thêm ', h('a', { href: '#/reflex' }, 'Phản xạ câu'), ' hoặc ', h('a', { href: '#/speaking' }, 'Nói'), '.')));

  if (day.carry.length) root.append(h('div', { style: { margin: '16px 0' } }, notice('warn', '↻', `Có ${day.carry.length} từ hôm trước chưa đạt. Chúng đã được thêm vào phần Củng cố hôm nay: `, h('span', { class: 'zh' }, day.carry.map((id) => all.find((w) => w.id === id)?.hanzi).filter(Boolean).join('、')))));

  for (const block of ['Ôn lại', 'Mới', 'Củng cố']) {
    const ts = tasks.filter((t) => t.block === block);
    if (!ts.length) continue;
    root.append(h('div', { class: 'section-title' }, h('h2', null, block)), h('div', { class: 'card' }, ts.map((t) => {
      const r = day.tasks[t.key];
      const low = r?.score != null && r.score < PASS;
      return h('div', { class: 'q' }, h('div', { class: 'row between' },
        h('input', { type: 'checkbox', checked: !!r, 'aria-label': `Đánh dấu xong: ${t.title}`, style: { width: '22px', height: '22px', accentColor: 'var(--jade)' }, onchange: (e) => { if (e.target.checked) completeTask(t.key); else undoTask(t.key); ctx.navigate('#/today'); } }),
        h('div', { style: { flex: '1 1 200px' } }, h('strong', { style: r ? { color: 'var(--ink-3)' } : null }, t.title), h('div', { class: 'small muted' }, `${t.desc} · ${t.min} phút`)),
        r?.score != null ? h('span', { class: `badge ${low ? 'gold' : 'jade'}` }, `${r.score}${low ? ', nên làm lại' : ''}`) : null,
        h('a', { class: `btn sm${t === next ? ' primary' : ''}`, href: t.href }, r ? 'Làm lại' : 'Làm')));
    })));
  }

  if (day.words.length) root.append(h('div', { class: 'section-title' }, h('h2', null, 'Từ mới hôm nay')), h('div', { class: 'vocab-chips' }, day.words.map((id) => words.find((w) => w.id === id)).filter(Boolean).map((w) => h('button', { class: 'vchip', onclick: () => say(w.hanzi) }, h('span', { class: 'py' }, w.pinyin), h('span', { class: 'zh' }, w.hanzi), h('span', { class: 'small muted' }, w.meaning_vi)))));

  // Tiến độ và ngày dự kiến
  const st = vocabState();
  const learned = words.filter((w) => st[w.id]?.reviews || st[w.id]?.known).length;
  const remain = words.length - learned;
  const idx = ctx.levels.findIndex((l) => levelKey(l) === String(ctx.level));
  const box = h('div', { class: 'card' },
    h('div', { class: 'kv' }, h('div', null, h('strong', null, lvName), h('div', { class: 'progress', style: { marginTop: '6px' } }, h('i', { style: { width: `${words.length ? (100 * learned) / words.length : 0}%` } }))), h('span', { class: 'small muted' }, `${learned}/${words.length} từ`)));
  root.append(h('div', { class: 'section-title' }, h('h2', null, 'Đường tới HSK 4')), box);
  if (!remain && ctx.levels[idx + 1]) box.append(h('p', null, `Bạn đã học hết từ ${lvName}. `, h('button', { class: 'btn primary', onclick: () => { setSettings({ level: levelKey(ctx.levels[idx + 1]) }); ctx.navigate('#/today'); } }, `Chuyển sang ${ctx.levels[idx + 1].name_vi}`)));
  const upTo4 = ctx.levels.slice(idx, 4);
  if (upTo4.length) Promise.all(upTo4.map((l) => getVocab(levelKey(l)))).then((L) => {
    if (!ctx.isCurrent()) return;
    let sum = 0;
    L.forEach((ws, i) => { sum += ws.filter((w) => !st[w.id]?.reviews && !st[w.id]?.known).length; if (sum) box.append(h('div', { class: 'kv' }, h('span', null, `Học hết từ ${upTo4[i].name_vi}`), h('span', { class: 'small muted' }, `khoảng ${forecast(sum).toLocaleDateString('vi-VN')}`))); });
    box.append(h('p', { class: 'small muted' }, 'Tính theo số từ mỗi ngày trong ', h('a', { href: '#/settings' }, 'Cài đặt'), ', chưa gồm thời gian luyện đề. Nghỉ ngày nào thì lùi ngày đó.'));
  }).catch(() => { /* chỉ là phần dự kiến */ });

  // Lịch sử các buổi
  const past = Object.entries(getProgress().daily).filter(([k]) => k < dayKey()).sort((a, b) => (a[0] < b[0] ? 1 : -1)).slice(0, 7);
  if (past.length) root.append(h('div', { class: 'section-title' }, h('h2', null, 'Các buổi gần đây')), h('div', { class: 'card' }, past.map(([k, d]) => h('div', { class: 'kv' }, h('span', null, `Buổi ${d.n} · ${k.split('-').reverse().join('/')}`), h('span', { class: 'small muted' }, `${Object.keys(d.tasks).length} việc${d.tasks.test?.score != null ? ` · kiểm tra ${d.tasks.test.score} điểm` : ''}`)))));
}

const say = (t, rate) => { stopSpeaking(); return speak(t, { rate }).catch((e) => toast(e.message, 'err')); };
const back = (title) => h('div', { class: 'row', style: { marginBottom: '14px' } }, h('a', { class: 'btn sm ghost', href: '#/today' }, '‹ Bài hôm nay'), h('strong', null, title));
const doneCard = (msg) => h('div', { class: 'card', style: { textAlign: 'center' } }, emptyState('好', msg), h('a', { class: 'btn primary', href: '#/today' }, 'Về bài hôm nay'));

// ---------- Thẻ tự nhớ rồi chấm mức nhớ ----------
function recall(stage, list, onDone) {
  const queue = [...list]; let i = 0, open = false;
  const show = () => {
    if (i >= queue.length) { document.removeEventListener('keydown', onKey); onDone(); return; }
    const w = queue[i];
    clear(stage).append(h('div', { class: 'progress', style: { marginBottom: '14px' } }, h('i', { style: { width: `${(100 * i) / queue.length}%` } })),
      h('div', { class: 'card', style: { textAlign: 'center' } },
        h('div', { class: 'zh zh-serif', style: { fontSize: '3.4rem', lineHeight: 1.2 } }, w.hanzi),
        open ? h('div', null, h('div', { style: { fontSize: '1.2rem', color: 'var(--red)' } }, w.pinyin), h('p', { style: { fontWeight: 600 } }, w.meaning_vi), w.example ? h('div', { class: 'small' }, h('div', { class: 'zh' }, w.example.zh), h('div', { class: 'muted' }, w.example.vi)) : null)
          : h('p', { class: 'muted' }, 'Nhớ cách đọc và nghĩa, rồi mở ra xem'),
        h('div', { class: 'row', style: { justifyContent: 'center', marginTop: '14px' } }, open
          ? [['Quên', 0], ['Khó', 1], ['Nhớ', 2], ['Dễ', 3]].map(([l, r]) => h('button', { class: `btn${r === 2 ? ' primary' : ''}`, onclick: () => rate(r) }, `${l} · ${nextIntervalLabel(w.id, r)}`))
          : h('button', { class: 'btn primary lg', onclick: reveal }, 'Xem đáp án'))),
      open ? h('p', { class: 'small muted', style: { textAlign: 'center' } }, 'Phím 1-4 để chấm. Quên thì từ quay lại cuối lượt.') : null);
  };
  const reveal = () => { open = true; show(); say(queue[i].hanzi); };
  const rate = (r) => { const w = queue[i]; review(w.id, r); if (r === 0) queue.push(w); i++; open = false; show(); };
  const onKey = (e) => {
    if (e.target.matches('input,textarea,select')) return;
    if (!open && e.key === ' ') { e.preventDefault(); reveal(); } else if (open && /^[1-4]$/.test(e.key)) rate(Number(e.key) - 1);
  };
  document.addEventListener('keydown', onKey);
  show();
  return () => { document.removeEventListener('keydown', onKey); stopSpeaking(); };
}

// ---------- Từ mới ----------
function learn(root, { day, words }) {
  const list = day.words.map((id) => words.find((w) => w.id === id)).filter(Boolean);
  root.append(back('Từ mới'));
  if (!list.length) { root.append(doneCard('Hôm nay không có từ mới.')); return; }
  const stage = h('div', { style: { maxWidth: '640px', margin: '0 auto' } });
  root.append(stage);
  let i = 0, off = null;
  const show = () => {
    const w = list[i];
    clear(stage).append(h('div', { class: 'card' },
      h('div', { class: 'row between' }, h('span', { class: 'badge' }, `Từ ${i + 1}/${list.length}`), w.topic ? h('span', { class: 'small muted' }, w.topic) : null),
      h('div', { style: { textAlign: 'center', margin: '14px 0' } },
        h('div', { class: 'zh zh-serif', style: { fontSize: '3.8rem', lineHeight: 1.2 } }, w.hanzi),
        h('div', { style: { fontSize: '1.35rem', color: 'var(--red)' } }, w.pinyin),
        h('p', { style: { fontWeight: 600, fontSize: '1.1rem' } }, w.meaning_vi),
        h('div', { class: 'small muted' }, [w.pos, w.han_viet ? `Hán Việt: ${w.han_viet}` : null].filter(Boolean).join(' · ')),
        h('div', { class: 'row', style: { justifyContent: 'center', marginTop: '10px' } }, h('button', { class: 'btn', onclick: () => say(w.hanzi) }, icon('speaker'), ' Nghe'), h('button', { class: 'btn', onclick: () => say(w.hanzi, 0.55) }, 'Nghe chậm'))),
      w.example ? h('div', { class: 'ai-box' }, h('div', { class: 'row between' }, h('div', { style: { flex: '1 1 220px' } }, h('div', { class: 'zh' }, w.example.zh), h('div', { class: 'small muted' }, w.example.pinyin), h('div', { class: 'small' }, w.example.vi)), h('button', { class: 'btn sm round', 'aria-label': 'Nghe câu ví dụ', onclick: () => say(w.example.zh) }, icon('speaker')))) : null,
      h('div', { class: 'row between', style: { marginTop: '16px' } }, h('button', { class: 'btn', disabled: i === 0, onclick: () => { i--; show(); } }, 'Từ trước'),
        h('button', { class: 'btn primary', onclick: () => { if (i + 1 < list.length) { i++; show(); } else { stopSpeaking(); off = recall(stage, list, () => { completeTask('new'); clear(stage).append(doneCard(`Xong ${list.length} từ mới. Chúng sẽ quay lại ôn đúng lịch.`)); }); } } }, i + 1 < list.length ? 'Từ tiếp' : 'Giờ thử tự nhớ'))));
    say(w.hanzi);
  };
  show();
  return () => { off?.(); stopSpeaking(); };
}

// ---------- Ôn từ đến hạn ----------
function reviewDue(root, { all }) {
  root.append(back('Ôn từ đến hạn'));
  const list = dueWords(all).slice(0, 60);
  if (!list.length) { root.append(doneCard('Không có từ nào đến hạn.')); return; }
  const stage = h('div', { style: { maxWidth: '640px', margin: '0 auto' } });
  root.append(stage);
  return recall(stage, list, () => { completeTask('review'); clear(stage).append(doneCard(`Ôn xong ${list.length} từ.`)); });
}

// ---------- Nghe và nhại ----------
async function shadow(root, { day, ctx }) {
  root.append(back('Nghe và nhại theo'));
  const [all, voice] = await Promise.all([getSentences(day.level).catch(() => []), hasZhVoice().catch(() => false)]);
  if (!ctx.isCurrent()) return;
  if (!all.length) { root.append(notice('warn', '句', 'Cấp này chưa có câu luyện.')); return; }
  if (!voice) root.append(notice('warn', '🔇', 'Máy chưa có giọng đọc tiếng Trung. ', h('a', { href: '#/settings' }, 'Xem cách cài')));
  const list = pickSentences(all, planIds(day), day.level, 8, vocabState());
  const seen = new Set();
  let rec = null, alive = true;
  const btn = h('button', { class: 'btn primary lg', onclick: () => { completeTask('shadow'); ctx.navigate('#/today'); } }, 'Xong phần này');
  root.append(h('p', { class: 'muted' }, 'Mỗi câu: nghe chậm, nghe thường, rồi nói đè lên giọng đọc 3 lần. Bấm micro để xem máy nghe ra chữ gì.'),
    h('div', { class: 'card' }, list.map((s, k) => {
      const line = h('div', { class: 'zh', style: { fontSize: '1.35rem' } }, s.zh);
      const note = h('div', { class: 'small muted', 'aria-live': 'polite' });
      const row = h('div', { class: 'q' }, h('div', { class: 'small muted' }, s.py), line, h('div', { class: 'small' }, s.vi),
        h('div', { class: 'row', style: { marginTop: '8px' } },
          h('button', { class: 'btn sm', onclick: () => { seen.add(k); say(s.zh, 0.55); } }, 'Nghe chậm'), h('button', { class: 'btn sm', onclick: () => { seen.add(k); say(s.zh); } }, icon('speaker'), ' Nghe'),
          recognitionSupported() ? h('button', { class: 'btn sm', onclick: async (e) => {
            const b = e.currentTarget;
            if (rec) { rec.stop(); return; }
            stopSpeaking(); note.textContent = 'Đang nghe bạn nói…'; b.classList.add('ink');
            rec = startRecognition({});
            try {
              const t = await rec.promise;
              if (!alive) return;
              if (!t) note.textContent = 'Chưa nghe thấy gì, thử lại nhé.';
              else { clear(line).append(...markChars(s.zh, t).map((c) => h('span', { style: c.punct ? null : { color: c.ok ? 'var(--jade)' : 'var(--wrong)' } }, c.ch))); note.textContent = `Máy nghe ra: ${t} (khớp ${Math.round(100 * matchRatio(s.zh, t))}%). Máy đoán theo ngữ cảnh nên có thể bỏ sót lỗi thanh điệu.`; }
            } catch (err) { if (alive) note.textContent = err.message; }
            rec = null; b.classList.remove('ink');
          } }, icon('mic'), ' Nói') : null), note);
      return row;
    })), h('div', { style: { marginTop: '16px' } }, btn));
  return () => { alive = false; rec?.abort(); stopSpeaking(); };
}

// ---------- Viết tay ----------
async function write(root, { day, words, all, ctx }) {
  root.append(back('Viết tay'));
  const by = new Map(all.map((w) => [w.id, w]));
  const chars = await Promise.all(ctx.levels.slice(0, 4).map((l) => getCharacters(levelKey(l)).catch(() => []))).then((x) => new Map(x.flat().map((c) => [c.hanzi, c])));
  if (!ctx.isCurrent()) return;
  const done = getProgress().chars;
  const cand = [...new Set(planIds(day).map((id) => by.get(id)).filter(Boolean).flatMap((w) => [...w.hanzi]))];
  // Chữ chưa tập trước, ít nét trước
  const strokes = (z) => chars.get(z)?.strokes || 12;
  const list = [...cand].sort((a, b) => (done[a]?.count || 0) - (done[b]?.count || 0) || strokes(a) - strokes(b)).slice(0, 4);
  if (!list.length) { root.append(doneCard('Hôm nay chưa có chữ để viết.')); return; }
  const start = Object.fromEntries(list.map((z) => [z, done[z]?.count || 0]));
  const panel = h('div', { class: 'card char-panel' });
  const strip = h('div', { class: 'choices', style: { marginBottom: '14px' } });
  const meta = (z) => { const w = words.find((x) => x.hanzi === z); return chars.get(z) || { hanzi: z, pinyin: w?.pinyin || '', meaning_vi: w?.meaning_vi || '' }; };
  const draw = () => {
    const d = getProgress().chars; const ok = (z) => (d[z]?.count || 0) > start[z];
    clear(strip).append(...list.map((z) => h('button', { class: `choice${practice.current?.hanzi === z ? ' sel' : ''}`, onclick: () => { practice.select(meta(z)); draw(); } }, h('span', { class: 'zh', style: { fontSize: '1.6rem' } }, z), ok(z) ? '✓' : null)));
    if (list.every(ok) && !day.tasks.write) { completeTask('write'); day.tasks.write = {}; toast('Viết đủ 4 chữ rồi. Chép thêm mỗi chữ 3 lần ra vở nhé.', 'ok'); }
  };
  const practice = makePractice(panel, () => draw());
  root.append(h('p', { class: 'muted' }, 'Xem thứ tự nét, bấm Tự viết và viết trên màn hình. Xong thì chép mỗi chữ 3 lần ra vở.'), strip, panel,
    h('div', { style: { marginTop: '16px' } }, h('button', { class: 'btn primary', onclick: () => { completeTask('write'); ctx.navigate('#/today'); } }, 'Xong phần này')));
  practice.select(meta(list[0])); draw();
  return () => practice.destroy();
}
