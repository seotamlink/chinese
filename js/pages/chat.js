// Hội thoại AI theo chủ đề (Gemini).
import { h, clear, pageHead, notice, toast, icon, emptyState } from '../ui.js';
import { getSpeaking, levelKey, sameLevel } from '../data.js';
import { hasKey } from '../settings.js';
import { generate, chatSystemPrompt } from '../gemini.js';
import { speak, stopSpeaking } from '../tts.js';
import { startRecognition, recognitionSupported, SR_UNSUPPORTED_MSG } from '../speech.js';
import { updateProgress } from '../storage.js';
import { dataProblem, levelName } from './common.js';

export async function render(root, params, ctx) {
  root.append(pageHead('Nói', '对话', 'Hội thoại với AI', 'Chọn một chủ đề. AI sẽ đóng vai và nói chuyện với bạn bằng tiếng Trung đúng trình độ.'));
  let data;
  try { data = await getSpeaking('topics'); } catch (e) { root.append(dataProblem(e, 'Chủ đề hội thoại')); return; }
  if (!ctx.isCurrent()) return;
  const topics = data.topics || [];
  let level = ctx.level;
  const body = h('div');
  root.append(body);
  let cleanupChat = null;

  const pick = () => {
    cleanupChat?.(); cleanupChat = null;
    clear(body);
    if (!hasKey()) body.append(h('div', { style: { marginBottom: '16px' } }, notice('warn', '🔑', 'Tính năng này cần API key Gemini miễn phí. ', h('a', { href: '#/settings' }, 'Hướng dẫn lấy key trong 1 phút →'))));
    body.append(h('div', { class: 'level-strip' }, ctx.levels.map((l) => h('button', { class: `level-chip${levelKey(l) === String(level) ? ' on' : ''}`, onclick: () => { level = levelKey(l); pick(); } }, l.name_vi))));
    const list = topics.filter((t) => sameLevel(t.level, level));
    if (!list.length) { body.append(emptyState('话', `Chưa có chủ đề cho ${levelName(ctx, level)}.`)); return; }
    body.append(h('div', { class: 'grid c3' }, list.map((t) => h('button', { class: 'card topic-card', onclick: () => { cleanupChat = chat(body, t, ctx, pick); } },
      h('div', { class: 'tzh' }, t.title_zh),
      h('h3', { style: { margin: '4px 0' } }, t.title_vi),
      h('p', { class: 'small muted', style: { margin: 0 } }, t.scenario_vi),
      h('div', { class: 'vocab-chips', style: { marginTop: '10px' } }, (t.key_vocab || []).slice(0, 4).map((v) => h('span', { class: 'badge' }, v.hanzi)))))));
  };
  pick();
  return () => cleanupChat?.();
}

function chat(root, topic, ctx, back) {
  clear(root);
  const history = []; // {role:'model'|'user', data}
  let showVi = false;
  let autoSpeak = true;
  let busy = false;
  let rec = null;
  let userTurns = 0;
  const maxTurns = topic.max_turns || 10;
  const log = h('div', { class: 'chat-log', 'aria-live': 'polite' });
  const input = h('textarea', { class: 'textarea zh', rows: 1, placeholder: 'Nói hoặc gõ chữ Hán, pinyin…', lang: 'zh-CN', 'aria-label': 'Câu trả lời của bạn' });
  const micBtn = h('button', { class: 'btn round rec', title: 'Nói', 'aria-label': 'Bấm để nói' }, icon('mic'));
  const sendBtn = h('button', { class: 'btn round primary', 'aria-label': 'Gửi' }, icon('send'));
  const hintBtn = h('button', { class: 'btn sm ghost', type: 'button', disabled: !hasKey(), onclick: () => showHints() }, 'Gợi ý trả lời');
  const undoBtn = h('button', { class: 'btn sm ghost', type: 'button', hidden: true, onclick: () => undo() }, 'Sửa câu vừa nói');
  const hintBox = h('div', { class: 'chat-hints' });
  const box = h('div', { class: 'card chat-box' }, log, h('div', { class: 'chat-tools' }, h('div', { class: 'row' }, hintBtn, undoBtn), hintBox), h('div', { class: 'chat-input' }, micBtn, input, sendBtn));
  const fit = () => { input.style.height = '44px'; input.style.height = `${Math.min(140, input.scrollHeight + 2)}px`; };
  const setInput = (t) => { input.value = t; fit(); };
  if (!hasKey()) { input.disabled = true; sendBtn.disabled = true; micBtn.disabled = true; }
  const fbBox = h('div');
  const side = h('aside', { class: 'card stack' },
    h('button', { class: 'btn sm ghost', onclick: back }, '‹ Đổi chủ đề'),
    h('div', null, h('div', { class: 'tzh zh-serif', style: { color: 'var(--red)', fontWeight: 700 } }, topic.title_zh), h('h3', { style: { margin: '2px 0 6px' } }, topic.title_vi), h('p', { class: 'small', style: { margin: 0 } }, topic.scenario_vi)),
    topic.ai_role_vi ? h('div', { class: 'small' }, h('strong', null, 'AI đóng vai: '), topic.ai_role_vi) : null,
    h('div', null, h('div', { class: 'small muted' }, 'Mục tiêu'), h('ul', { class: 'small', style: { margin: '4px 0 0', paddingLeft: '18px' } }, (topic.goals_vi || []).map((g) => h('li', null, g)))),
    h('div', null, h('div', { class: 'small muted', style: { marginBottom: '6px' } }, 'Từ vựng gợi ý (chạm để nghe & chèn)'),
      h('div', { class: 'vocab-chips' }, (topic.key_vocab || []).map((v) => h('button', { class: 'vchip', onclick: () => { speak(v.hanzi).catch(() => {}); setInput(input.value + v.hanzi); input.focus(); } }, h('span', { class: 'py' }, v.pinyin), h('span', { class: 'zh' }, v.hanzi), h('span', { class: 'small muted' }, v.vi))))),
    h('div', { class: 'small' },
      h('label', { style: { display: 'block' } }, h('input', { type: 'checkbox', onchange: (e) => { showVi = e.target.checked; box.classList.toggle('hide-vi', !showVi); } }), ' Hiện dịch tiếng Việt'),
      h('label', { style: { display: 'block', marginTop: '8px' } }, h('input', { type: 'checkbox', checked: true, onchange: (e) => { autoSpeak = e.target.checked; } }), ' AI tự đọc to')),
    h('button', { class: 'btn ink', disabled: !hasKey(), onclick: () => feedback() }, '📝 Sửa lỗi cho tôi'),
    fbBox);
  box.classList.add('hide-vi');
  root.append(h('div', { class: 'chat-shell' }, side, h('div', null,
    !hasKey() ? h('div', { style: { marginBottom: '12px' } }, notice('warn', '🔑', 'Chưa có API key — bạn chỉ xem được câu mở đầu. ', h('a', { href: '#/settings' }, 'Thêm key'))) : null,
    !recognitionSupported() ? h('div', { style: { marginBottom: '12px' } }, notice('warn', '🎙', SR_UNSUPPORTED_MSG)) : null,
    box)));

  function aiMsg(d) {
    const el = h('div', { class: 'msg ai' },
      h('div', { class: 'who' }, topic.ai_role_vi || 'AI', h('button', { class: 'btn ghost sm', style: { minHeight: '24px', padding: '0 6px' }, 'aria-label': 'Nghe lại', onclick: () => speak(d.zh, { speaker: '女' }).catch(() => {}) }, icon('speaker'))),
      h('div', { class: 'bubble' }, d.pinyin ? h('span', { class: 'py' }, d.pinyin) : null, h('div', { class: 'zh', lang: 'zh-CN' }, d.zh), d.vi ? h('span', { class: 'vi' }, d.vi) : null));
    log.append(el); log.scrollTop = log.scrollHeight;
    if (autoSpeak) speak(d.zh, { speaker: '女' }).catch(() => {});
    return el;
  }
  function userMsg(text) {
    const corr = h('div');
    const el = h('div', { class: 'msg me' }, h('div', { class: 'who' }, 'Bạn'), h('div', { class: 'bubble' }, h('div', { class: 'zh', lang: 'zh-CN' }, text)), corr);
    log.append(el); log.scrollTop = log.scrollHeight;
    return { el, corr };
  }
  const S = (x) => (typeof x === 'string' && x !== 'null' ? x.trim() : '');
  const cleanHints = (x) => (Array.isArray(x) ? x : []).map((q) => ({ zh: S(q?.zh), pinyin: S(q?.pinyin), vi: S(q?.vi) })).filter((q) => q.zh).slice(0, 2);
  const script = (list) => list.map((m) => (m.role === 'user' ? `Học viên: ${m.data}` : `Bạn (vai đóng): ${m.data.zh}`)).join('\n');
  const typing = () => { const t = h('div', { class: 'msg ai' }, h('div', { class: 'bubble' }, h('span', { class: 'typing' }, h('i'), h('i'), h('i')))); log.append(t); log.scrollTop = log.scrollHeight; return t; };

  // câu mở đầu
  history.push({ role: 'model', data: { zh: topic.starter.zh, pinyin: topic.starter.pinyin, vi: topic.starter.vi, hints: [] } });
  aiMsg(topic.starter);

  // Gợi ý: có sẵn theo câu hỏi cuối, câu mở đầu thì hỏi AI lúc bấm
  let last = null;
  async function showHints() {
    if (hintBox.firstChild) { clear(hintBox); return; }
    const q = history[history.length - 1];
    if (busy || q.role !== 'model') return;
    if (!q.data.hints.length) {
      hintBtn.disabled = true;
      try {
        const r = await generate({ prompt: `Học viên Việt Nam trình độ HSK ${topic.level} đang luyện nói. Tình huống: ${topic.scenario_vi}\n${script(history)}\n\nViết 2 câu trả lời mẫu ngắn, khác ý nhau, chỉ dùng từ HSK ${topic.level} trở xuống, để học viên đáp câu cuối. Trả về JSON {"hints": [{"zh": "", "pinyin": "", "vi": ""}]}`, temperature: 0.4, maxTokens: 2048 });
        q.data.hints = cleanHints(r.hints);
      } catch (e) { toast(e.message, 'err'); }
      hintBtn.disabled = false;
      if (q !== history[history.length - 1] || !q.data.hints.length) return;
    }
    clear(hintBox).append(...q.data.hints.map((x) => h('button', { class: 'vchip', type: 'button', onclick: () => { speak(x.zh, { speaker: '男' }).catch(() => {}); setInput(x.zh); input.focus(); } }, h('span', { class: 'py' }, x.pinyin), h('span', { class: 'zh' }, x.zh), h('span', { class: 'small muted' }, x.vi))));
    log.scrollTop = log.scrollHeight;
  }
  // Máy nghe nhầm hoặc nói lỡ: gỡ lượt cuối, đưa câu về ô nhập để sửa
  function undo() {
    if (!last || busy) return;
    stopSpeaking();
    last.els.forEach((x) => x.remove());
    history.splice(last.at); userTurns--;
    setInput(last.text); last = null; undoBtn.hidden = true; clear(hintBox); input.focus();
  }

  async function send() {
    const text = input.value.trim();
    if (!text || busy) return;
    if (!hasKey()) { toast('Cần API key Gemini – vào Cài đặt.', 'err'); return; }
    stopSpeaking();
    busy = true; sendBtn.disabled = true;
    setInput(''); clear(hintBox); undoBtn.hidden = true;
    const at = history.length, { el: mine, corr: corrBox } = userMsg(text);
    history.push({ role: 'user', data: text });
    userTurns++;
    const t = typing();
    try {
      const asked = history[at - 1].data.zh;
      const prompt = `Hội thoại đến giờ:\n${script(history.slice(0, at))}\n\nCâu vừa hỏi: ${asked}\nHọc viên vừa đáp: ${text}\n\nXét câu đáp rồi trả JSON.`;
      const sys = chatSystemPrompt(topic, levelName(ctx, topic.level)) + (userTurns >= maxTurns ? '\nĐây là lượt cuối: trong zh hãy chào tạm biệt tự nhiên, không hỏi thêm.' : '');
      // AI bận thì đợi chút rồi thử lại; AI quên hỏi tiếp thì nhắc lại một lần
      const ask = async (extra = '') => {
        for (let n = 0; ; n++) {
          try { return await generate({ system: sys, prompt: prompt + extra, temperature: 0.5, live: true }); } catch (e) {
            if (n >= 2 || !(e.status >= 500 || e.status === 429 || e.code === 'BAD_JSON')) throw e;
            await new Promise((ok) => setTimeout(ok, 1500 * (n + 1)));
          }
        }
      };
      let r = await ask();
      if (userTurns < maxTurns && !/[？?]/.test(S(r?.zh))) r = await ask('\nNhớ: zh phải kết thúc bằng một câu hỏi, và status chỉ "ok" khi câu đáp đúng vào câu vừa hỏi.').catch(() => r);
      t.remove();
      const d = { zh: S(r?.zh), pinyin: S(r?.pinyin), vi: S(r?.vi), hints: cleanHints(r?.hints) };
      if (!d.zh) throw new Error('AI trả lời chưa đủ. Bấm gửi lại nhé.');
      const better = S(r.better_zh), bare = (x) => x.replace(/[^㐀-鿿]/g, '');
      if (r.status !== 'ok' && better && bare(better) !== bare(text)) corrBox.append(h('div', { class: 'correction' },
        h('div', { class: 'small muted' }, r.status === 'unclear' ? 'Câu này chưa khớp câu hỏi. Có thể nói:' : 'Nên nói:'),
        h('div', { class: 'row', style: { gap: '4px' } }, h('strong', { class: 'zh' }, better), h('button', { class: 'btn ghost sm', type: 'button', style: { minHeight: '24px', padding: '0 6px' }, 'aria-label': 'Nghe câu đúng', onclick: () => speak(better, { speaker: '女' }).catch(() => {}) }, icon('speaker'))),
        S(r.better_pinyin) ? h('div', { class: 'small' }, S(r.better_pinyin)) : null, S(r.why_vi) ? h('div', { class: 'small' }, S(r.why_vi)) : null));
      history.push({ role: 'model', data: d });
      last = { at, text, els: [mine, aiMsg(d)] }; undoBtn.hidden = userTurns >= maxTurns;
      if (userTurns === maxTurns) log.append(h('div', { class: 'small muted', style: { textAlign: 'center' } }, `Bạn đã nói ${maxTurns} lượt 🎉 Bấm "Sửa lỗi cho tôi" để nhận nhận xét tổng kết.`));
      updateProgress((p) => { p.chat.messages++; if (userTurns === 1) p.chat.sessions++; });
    } catch (e) {
      t.remove();
      history.length = at; userTurns--; mine.remove();
      toast(e.message, 'err');
      setInput(text);
    }
    busy = false; sendBtn.disabled = false;
    log.scrollTop = log.scrollHeight;
  }

  async function feedback() {
    const mine = history.filter((m) => m.role === 'user').map((m) => m.data);
    if (!mine.length) { toast('Hãy nói vài câu trước đã nhé!'); return; }
    clear(fbBox).append(h('p', { class: 'small' }, h('span', { class: 'spinner' }), ' AI đang xem lại các câu của bạn…'));
    try {
      const transcript = history.map((m) => (m.role === 'user' ? `Học viên: ${m.data}` : `AI: ${m.data.zh}`)).join('\n');
      const r = await generate({ prompt: `Bạn là giáo viên tiếng Trung cho người Việt (trình độ HSK ${topic.level}). Đây là đoạn hội thoại luyện nói:\n${transcript}\n\nHãy nhận xét các câu của HỌC VIÊN bằng tiếng Việt. Trả về JSON: {"score": số 0-10, "summary_vi": "nhận xét chung ngắn", "mistakes": [{"you": "câu học viên", "better": "câu sửa tiếng Trung", "pinyin": "pinyin câu sửa", "note_vi": "giải thích lỗi"}], "tips_vi": ["mẹo 1", "mẹo 2"]}`, temperature: 0.3 });
      clear(fbBox).append(h('div', { class: 'ai-box' },
        h('strong', null, `Điểm: ${r.score ?? '—'}/10`), h('p', { style: { margin: '4px 0' } }, r.summary_vi || ''),
        (r.mistakes || []).map((m) => h('div', { style: { borderTop: '1px dashed var(--line-2)', paddingTop: '6px', marginTop: '6px' } },
          h('div', { class: 'zh small', style: { textDecoration: 'line-through', opacity: 0.7 } }, m.you), h('div', { class: 'zh' }, '→ ', m.better), m.pinyin ? h('div', { class: 'py' }, m.pinyin) : null, h('div', { class: 'small' }, m.note_vi))),
        (r.tips_vi || []).length ? h('ul', { class: 'small', style: { paddingLeft: '18px', margin: '6px 0 0' } }, r.tips_vi.map((x) => h('li', null, x))) : null));
    } catch (e) { clear(fbBox).append(notice('err', '⚠️', e.message)); }
  }

  sendBtn.addEventListener('click', send);
  input.addEventListener('input', fit);
  input.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send(); } });
  micBtn.addEventListener('click', async () => {
    if (!recognitionSupported()) { toast(SR_UNSUPPORTED_MSG, 'err'); return; }
    if (rec) { rec.stop(); return; }
    stopSpeaking();
    micBtn.classList.add('on');
    const base = input.value;
    rec = startRecognition({ onInterim: (t) => { setInput(base + t); } });
    try {
      const t = await rec.promise;
      setInput(base + t);
      if (t) send();
    } catch (e) { toast(e.message, 'err'); }
    rec = null; micBtn.classList.remove('on');
  });
  return () => { rec?.abort(); stopSpeaking(); };
}
