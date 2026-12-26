// Khóa thanh điệu 7 ngày + luyện thanh hay nhầm.
import { h, clear, pageHead, notice, toast, icon, shuffle } from '../ui.js';
import { sayHuman, loadClips, stopSpeaking, hasZhVoice } from '../tts.js';
import { getProgress, updateProgress } from '../storage.js';
import { completeTask, nextToneDay, today, PASS } from '../plan.js';
import { TONES, SINGLES, PAIRS, SANDHI3, BUYI, DAYS } from '../tone-data.js';

const N = 15;
const NSH = 'http://www.w3.org/2000/svg';
function curve(t, w = 60) {
  const s = document.createElementNS(NSH, 'svg');
  s.setAttribute('viewBox', '0 0 60 42'); s.setAttribute('width', w); s.setAttribute('aria-hidden', 'true');
  const p = document.createElementNS(NSH, 'path');
  p.setAttribute('d', TONES[t].path); p.setAttribute('fill', 'none'); p.setAttribute('stroke', 'currentColor'); p.setAttribute('stroke-width', '4'); p.setAttribute('stroke-linecap', 'round'); p.setAttribute('stroke-linejoin', 'round');
  s.append(p); return s;
}
const curves = (combo, w) => h('span', { style: { display: 'inline-flex', gap: '6px' } }, combo.split('-').map((t) => curve(t, w)));
const draw = (arr, n) => { const out = []; while (out.length < n) out.push(...shuffle(arr)); return out.slice(0, n); };

const single = (tones, n) => {
  // chia đều các thanh để không đoán mò theo tần suất
  const per = tones.flatMap((t) => draw(SINGLES.filter((x) => x[2] === t), Math.ceil(n / tones.length)));
  return shuffle(per).slice(0, n).map(([zh, py, t]) => ({ zh, py, ans: String(t), opts: tones.map(String), say: 'Thanh mấy?', heard: [t] }));
};
const pairQ = (n) => draw(Object.entries(PAIRS).flatMap(([c, ws]) => ws.map((w) => [c, w])), n).map(([c, [zh, py, vi]]) => ({
  zh, py, vi, ans: c, say: 'Cặp thanh nào?', opts: shuffle([c, ...shuffle(Object.keys(PAIRS).filter((x) => x !== c && (x[0] === c[0] || x[2] === c[2]))).slice(0, 3)]),
}));
function questions(kind, tones) {
  if (kind === 'single') return single(tones, N);
  if (kind === 'pair') return pairQ(N);
  if (kind === 'sandhi') return shuffle(SANDHI3).map(([zh, py, c, vi]) => ({ zh, py, vi, ans: c, show: true, say: 'Đọc thành cặp thanh nào?', opts: ['2-3', '3-1', '3-2', '3-4'], why: c === '2-3' ? 'Hai thanh 3 liền nhau: âm đầu lên thanh 2.' : 'Chỉ một thanh 3, giữ nguyên.' }));
  if (kind === 'buyi') return shuffle(BUYI).map(([zh, a, py, vi, why]) => ({ zh, py, vi, ans: a, show: true, say: `Chữ ${zh[0]} đọc là gì?`, opts: zh[0] === '不' ? ['bù', 'bú'] : ['yì', 'yí'], why }));
  return shuffle([...single([1, 2, 3, 4], 10), ...pairQ(10)]);
}

export async function render(root, params, ctx) {
  const [voice, clips] = await Promise.all([hasZhVoice().catch(() => false), loadClips()]);
  if (!ctx.isCurrent()) return;
  const d = params.day;
  root.append(pageHead('Nền tảng', '声调', 'Thanh điệu', 'Bảy buổi ngắn để tai phân biệt được bốn thanh. Đeo tai nghe thì dễ hơn.'));
  if (!voice && !Object.keys(clips).length) { root.append(notice('warn', '🔇', 'Máy chưa có giọng đọc tiếng Trung nên chưa luyện nghe được. ', h('a', { href: '#/settings' }, 'Xem cách cài giọng'))); return; }
  if (d === 'weak') return drill(root, { title: 'Luyện thanh hay nhầm', learn: 'Câu hỏi tập trung vào các thanh bạn sai nhiều.', kind: 'weak' }, 'weak', ctx);
  if (/^[1-7]$/.test(d || '')) return drill(root, DAYS[d - 1], Number(d), ctx);
  return overview(root, ctx);
}

const pct = (a, b) => (b ? Math.round((100 * a) / b) : 0);
function weakTones(stats) {
  return [1, 2, 3, 4].map((t) => { const r = stats[t] || {}; const n = Object.values(r).reduce((a, b) => a + b, 0); return { t, n, ok: r[t] || 0, r }; });
}

function overview(root) {
  const credit = h('p', { class: 'small muted', style: { marginTop: '16px' } }, 'Âm đơn và phần lớn từ đôi là giọng người thật, từ ', h('a', { href: 'https://github.com/hugolpz/audio-cmn', target: '_blank', rel: 'noopener' }, 'Audio-CMN'), ' (Chen Wang, Yue Tan, Nicolas Vion, Hugo Lopez), giấy phép CC BY-SA 4.0. Vài từ còn thiếu dùng giọng máy.');
  const p = getProgress();
  const next = nextToneDay(p);
  root.append(h('div', { class: 'grid c4' }, [1, 2, 3, 4].map((t) => h('div', { class: 'card' },
    h('div', { class: 'row between' }, h('strong', null, TONES[t].name), h('button', { class: 'btn sm round', 'aria-label': `Nghe ${TONES[t].name}`, onclick: () => sayHuman(SINGLES[t - 1][0]).catch((e) => toast(e.message, 'err')) }, icon('speaker'))),
    h('div', { style: { color: 'var(--red)', margin: '8px 0' } }, curve(t, 90)),
    h('div', { class: 'zh' }, SINGLES[t - 1][1], ' ', SINGLES[t - 1][0]),
    h('div', { class: 'small muted' }, TONES[t].tip)))));
  root.append(h('div', { class: 'section-title' }, h('h2', null, 'Khóa 7 ngày')),
    h('div', { class: 'card' }, DAYS.map((x, i) => {
      const r = p.tones.days[i + 1];
      return h('div', { class: 'q' }, h('div', { class: 'row between' },
        h('div', { style: { flex: '1 1 240px' } }, h('strong', null, `Ngày ${i + 1}. ${x.title}`), h('div', { class: 'small muted' }, x.learn)),
        r ? h('span', { class: `badge ${r.pass ? 'jade' : 'gold'}` }, `${r.best}%`) : null,
        h('a', { class: `btn sm${next === i + 1 ? ' primary' : ''}`, href: `#/tones/${i + 1}` }, r ? 'Làm lại' : 'Bắt đầu')));
    })));
  const w = weakTones(p.tones.stats);
  if (w.some((x) => x.n)) root.append(h('div', { class: 'section-title' }, h('h2', null, 'Thanh nào hay nhầm')),
    h('div', { class: 'card' }, w.map((x) => {
      const bad = Object.entries(x.r).filter(([k]) => Number(k) !== x.t).sort((a, b) => b[1] - a[1])[0];
      return h('div', { class: 'kv' }, h('strong', null, TONES[x.t].name), h('span', { class: 'small muted' }, x.n ? `đúng ${pct(x.ok, x.n)}%${bad ? `, hay nhầm sang ${TONES[bad[0]].name.toLowerCase()}` : ''}` : 'chưa có dữ liệu'));
    }), h('a', { class: 'btn', style: { marginTop: '12px' }, href: '#/tones/weak' }, 'Luyện thanh hay nhầm')));
  root.append(credit);
}

function drill(root, day, no, ctx) {
  let qs;
  if (day.kind === 'weak') {
    const w = weakTones(getProgress().tones.stats).sort((a, b) => pct(a.ok, a.n || 1) - pct(b.ok, b.n || 1));
    const a = w[0]; const conf = Object.entries(a.r).filter(([k]) => Number(k) !== a.t).sort((x, y) => y[1] - x[1])[0];
    const set = [...new Set([a.t, conf ? Number(conf[0]) : w[1].t])].sort();
    qs = single(set, N);
  } else qs = questions(day.kind, day.tones);
  let i = 0, right = 0, picked = null;
  const miss = [];
  const stage = h('div', { class: 'card', style: { maxWidth: '640px', margin: '0 auto' } });
  root.append(h('div', { class: 'row', style: { marginBottom: '12px' } }, h('a', { class: 'btn sm ghost', href: '#/tones' }, '‹ Tất cả buổi'), h('strong', null, typeof no === 'number' ? `Ngày ${no}. ${day.title}` : day.title)), stage);
  const play = (slow) => sayHuman(qs[i].zh, { slow: !!slow, speaker: i % 3 === 2 ? '男' : '女' }).catch((e) => toast(e.message, 'err'));
  const label = (o) => (/^\d$/.test(o) ? h('span', { class: 'row', style: { gap: '8px' } }, curve(o, 34), TONES[o].name) : /^\d-\d$/.test(o) ? h('span', { class: 'row', style: { gap: '8px' } }, curves(o, 26), o) : h('strong', null, o));
  const intro = () => clear(stage).append(h('h3', null, day.title), h('p', null, day.learn),
    (day.tones || []).map((t) => h('div', { class: 'row', style: { margin: '8px 0' } }, h('span', { style: { color: 'var(--red)' } }, curve(t, 50)), h('div', { style: { flex: '1 1 200px' } }, h('strong', null, `${TONES[t].name}: ${TONES[t].shape}`), h('div', { class: 'small muted' }, TONES[t].tip)))),
    h('p', { class: 'small muted' }, `${qs.length} câu, đạt từ ${PASS}%. Phím 1-4 để chọn, phím cách để nghe lại.`),
    h('button', { class: 'btn primary lg', onclick: () => { started = true; show(); play(); } }, 'Bắt đầu'));
  let started = false;
  const choose = (o) => {
    if (picked != null || !started || i >= qs.length) return;
    picked = o;
    const q = qs[i];
    const ok = o === q.ans;
    if (ok) right++; else miss.push(q);
    if (q.heard) updateProgress((p) => { const s = p.tones.stats; s[q.ans] = s[q.ans] || {}; s[q.ans][o] = (s[q.ans][o] || 0) + 1; });
    show();
    if (!ok) play(true);
  };
  const next = () => { if (picked == null) return; picked = null; i++; if (i >= qs.length) return finish(); show(); play(); };
  const show = () => {
    const q = qs[i];
    clear(stage).append(
      h('div', { class: 'progress', style: { marginBottom: '16px' } }, h('i', { style: { width: `${(100 * i) / qs.length}%` } })),
      h('div', { class: 'row', style: { justifyContent: 'center', marginBottom: '14px' } }, h('button', { class: 'btn primary', onclick: () => play() }, icon('speaker'), ' Nghe'), h('button', { class: 'btn', onclick: () => play(true) }, 'Nghe chậm')),
      q.show ? h('div', { style: { textAlign: 'center', marginBottom: '10px' } }, h('span', { class: 'zh', style: { fontSize: '2rem' } }, q.zh), h('div', { class: 'small muted' }, q.vi)) : null,
      h('p', { style: { textAlign: 'center' } }, q.say),
      h('div', { class: 'choices', style: { justifyContent: 'center' } }, q.opts.map((o, k) => h('button', { class: `choice${picked != null ? (o === q.ans ? ' is-right' : o === picked ? ' is-wrong' : '') : ''}`, disabled: picked != null, onclick: () => choose(o) }, h('span', { class: 'k' }, k + 1), label(o)))),
      picked != null ? h('div', { style: { textAlign: 'center', marginTop: '16px' }, 'aria-live': 'polite' },
        h('strong', { style: { color: picked === q.ans ? 'var(--jade)' : 'var(--wrong)' } }, picked === q.ans ? 'Đúng' : 'Chưa đúng'),
        h('div', { class: 'zh', style: { fontSize: '1.4rem' } }, `${q.zh} ${q.py}`), q.vi && !q.show ? h('div', { class: 'small muted' }, q.vi) : null, q.why ? h('div', { class: 'small' }, q.why) : null,
        h('button', { class: 'btn primary', style: { marginTop: '12px' }, onclick: next }, i + 1 < qs.length ? 'Câu tiếp' : 'Xem kết quả')) : null);
  };
  const finish = () => {
    const score = pct(right, qs.length); const pass = score >= PASS;
    let first = null;
    if (typeof no === 'number') {
      updateProgress((p) => { const o = p.tones.days[no] || {}; p.tones.days[no] = { best: Math.max(score, o.best || 0), last: score, first: o.first ?? score, pass: o.pass || pass, date: new Date().toISOString() }; first = p.tones.days[1]?.first ?? null; });
      if (pass && today()?.tone === no) completeTask('tone', { score });
    }
    clear(stage).append(h('div', { class: 'result-hero' }, h('div', { class: 'score' }, score, h('small', null, '%')),
      h('div', null, h('span', { class: `result-stamp ${pass ? 'pass' : 'fail'}` }, pass ? '通过' : '再练')),
      h('p', null, pass ? `Đúng ${right}/${qs.length} câu.` : `Đúng ${right}/${qs.length} câu. Cần ${PASS}% để sang buổi sau, nghe lại một lượt nữa nhé.`),
      no === 7 && first != null ? h('p', { class: 'muted' }, `Ngày đầu bạn được ${first}%.`) : null,
      h('div', { class: 'row', style: { justifyContent: 'center' } }, h('button', { class: `btn${pass ? '' : ' primary'}`, onclick: () => { stopSpeaking(); clear(root); ctx.navigate(location.hash); } }, 'Làm lại'), h('a', { class: `btn${pass ? ' primary' : ''}`, href: today() ? '#/today' : '#/tones' }, today() ? 'Về bài hôm nay' : 'Về danh sách')),
    ), miss.length ? h('div', null, h('h3', null, 'Nghe lại câu sai'), h('div', { class: 'vocab-chips' }, [...new Map(miss.map((q) => [q.zh, q])).values()].map((q) => h('button', { class: 'vchip', onclick: () => sayHuman(q.zh).catch(() => {}) }, h('span', { class: 'zh' }, q.zh), h('span', { class: 'small' }, q.py))))) : null);
  };
  const onKey = (e) => {
    if (!started || e.target.matches('input,textarea,select')) return;
    if (/^[1-4]$/.test(e.key) && i < qs.length && qs[i].opts[e.key - 1]) choose(qs[i].opts[e.key - 1]);
    else if (e.key === ' ' && i < qs.length) { e.preventDefault(); play(); }
    else if (e.key === 'Enter' && !e.target.matches('button,a') && picked != null) next();
  };
  document.addEventListener('keydown', onKey);
  intro();
  return () => { document.removeEventListener('keydown', onKey); stopSpeaking(); };
}
