import { SHARED_AI_URL } from '../config.js';
import { h, clear, pageHead, toast, notice, confirmDialog } from '../ui.js';
import { syncState, onSync, syncNow, listBackups, restoreBackup } from '../sync.js';
import { getSettings, setSettings } from '../settings.js';
import { testKey } from '../gemini.js';
import { zhVoices, speak, ttsSupported, voiceFor, isPoor, speakTeacher, stopSpeaking, mixPool, quality, NEURAL_VOICES, aiOnly, detectNeuralTts } from '../tts.js';
import { neuralHelp } from '../neural-help.js';
import { GOOGLE_VOICES } from '../google-voice.js';
import { recognitionSupported, recorderSupported } from '../speech.js';
import { exportAll, importAll, clearAll, storageAvailable } from '../storage.js';

const MODELS = [['auto', 'Tự chọn bản tốt nhất (nên dùng)'], ['gemini-4-carbon', 'Gemini 4 Carbon · giỏi nhất, cần bật thanh toán'], ['gemini-3.8-flash', 'Gemini 3.8 Flash · giỏi, nhanh'], ['gemini-flash-lite-latest', 'Gemini Flash Lite · nhẹ nhất']];

export async function render(root) {
  const s = getSettings();
  root.append(pageHead('Cài đặt', '设置', 'Cài đặt', 'API key và giọng đọc lưu riêng trên từng máy.'));
  if (!storageAvailable()) root.append(h('div', { style: { marginBottom: '16px' } }, notice('warn', '⚠️', 'Trình duyệt đang chặn bộ nhớ cục bộ (chế độ riêng tư?). Cài đặt và tiến độ chỉ giữ đến khi đóng tab.')));

  // ---------- AI ----------
  const keyInput = h('input', { class: 'input', type: 'password', value: s.geminiKey || '', placeholder: 'Dán API key dạng AIza…', autocomplete: 'off', spellcheck: false, 'aria-label': 'API key Gemini' });
  const modelInput = h('select', { class: 'select', style: { width: '100%', minWidth: 0 }, 'aria-label': 'Bản AI', onchange: () => saveKey() }, MODELS.map(([v, l]) => h('option', { value: v, selected: v === s.geminiModel }, l)));
  const keyStatus = h('div', { 'aria-live': 'polite' });
  const saveKey = () => { setSettings({ geminiKey: keyInput.value.trim(), geminiModel: modelInput.value }); toast('Đã lưu cài đặt AI', 'ok'); };
  root.append(h('div', { class: 'grid c2' },
    h('div', { class: 'card' },
      h('h2', null, '🤖 Trí tuệ nhân tạo (Gemini)'),
      SHARED_AI_URL ? h('div', { style: { marginBottom: '12px' } }, notice('ok', '✅', 'Key AI đã có trên máy chủ, mọi máy của bạn dùng chung. Ô dưới để trống là được.')) : null,
      h('label', { class: 'field' }, h('span', null, 'API key Gemini'),
        h('div', { class: 'row', style: { flexWrap: 'nowrap' } }, keyInput,
          h('button', { class: 'btn sm', type: 'button', onclick: (e) => { keyInput.type = keyInput.type === 'password' ? 'text' : 'password'; e.target.textContent = keyInput.type === 'password' ? 'Hiện' : 'Ẩn'; } }, 'Hiện')),
        h('div', { class: 'hint' }, 'Key chỉ lưu trong trình duyệt của bạn và được gửi thẳng tới Google, không qua máy chủ nào khác. Khi xuất tiến độ, key không được xuất.')),
      h('label', { class: 'field' }, h('span', null, 'Bản AI'), modelInput, h('div', { class: 'hint' }, 'Hết lượt hoặc bận thì web tự xuống bản nhẹ hơn.')),
      h('div', { class: 'row' },
        h('button', { class: 'btn primary', onclick: saveKey }, 'Lưu'),
        h('button', { class: 'btn', onclick: async (e) => {
          saveKey();
          const b = e.currentTarget; b.disabled = true;
          clear(keyStatus).append(h('p', { class: 'small' }, h('span', { class: 'spinner' }), ' Đang kiểm tra…'));
          try { const m = await testKey(keyInput.value.trim()); clear(keyStatus).append(notice('ok', '✅', `Key chạy tốt. Bản giỏi nhất dùng được lúc này: ${MODELS.find(([v]) => v === m)?.[1] || m}.`)); }
          catch (err) { clear(keyStatus).append(notice('err', '❌', err.message)); }
          b.disabled = false;
        } }, 'Kiểm tra key'),
        h('button', { class: 'btn ghost danger', onclick: () => { keyInput.value = ''; setSettings({ geminiKey: '' }); clear(keyStatus); toast('Đã xóa key'); } }, 'Xóa key')),
      h('div', { style: { marginTop: '12px' } }, keyStatus)),
    h('div', { class: 'card' },
      h('h2', null, 'Lấy API key miễn phí (≈1 phút)'),
      h('ol', { class: 'steps' },
        h('li', null, h('div', null, 'Mở ', h('a', { href: 'https://aistudio.google.com/app/apikey', target: '_blank', rel: 'noopener' }, 'aistudio.google.com/app/apikey'), ' và đăng nhập bằng tài khoản Google (Gmail).')),
        h('li', null, h('div', null, 'Nếu được hỏi, đồng ý điều khoản sử dụng của Google AI Studio.')),
        h('li', null, h('div', null, 'Bấm nút ', h('strong', null, '"Create API key"'), ' (Tạo khóa API). Chọn dự án mặc định hoặc tạo dự án mới.')),
        h('li', null, h('div', null, 'Sao chép chuỗi key (bắt đầu bằng ', h('code', null, 'AIza'), ').')),
        h('li', null, h('div', null, 'Dán vào ô bên cạnh → bấm ', h('strong', null, 'Lưu'), ' rồi ', h('strong', null, 'Kiểm tra key'), '.'))),
      h('p', { class: 'small muted', style: { marginTop: '12px' } }, 'Gói miễn phí có giới hạn số lượt mỗi phút/ngày — đủ cho học cá nhân. Không chia sẻ key cho người khác. Trên máy dùng chung, hãy xóa key sau khi học.'))));

  // ---------- Lịch học ----------
  root.append(h('div', { class: 'spacer' }), h('div', { class: 'card' },
    h('h2', null, '🗓 Lịch học mỗi ngày'),
    h('div', { class: 'grid c2' },
      h('label', { class: 'field' }, h('span', null, 'Số từ mới mỗi ngày'),
        h('select', { class: 'select', onchange: (e) => { setSettings({ wordsPerDay: Number(e.target.value) }); toast('Áp dụng từ ngày học kế tiếp', 'ok'); } }, [4, 5, 6, 8, 10, 12].map((n) => h('option', { value: n, selected: Number(s.wordsPerDay) === n }, `${n} từ`))),
        h('div', { class: 'hint' }, 'Bài hôm nay giữ nguyên, ngày sau mới đổi.')),
      h('label', { class: 'field' }, h('span', null, 'Ngày chỉ ôn, không học từ mới'),
        h('select', { class: 'select', onchange: (e) => { setSettings({ restDay: Number(e.target.value) }); toast('Áp dụng từ ngày học kế tiếp', 'ok'); } }, [[0, 'Chủ nhật'], [1, 'Thứ Hai'], [2, 'Thứ Ba'], [3, 'Thứ Tư'], [4, 'Thứ Năm'], [5, 'Thứ Sáu'], [6, 'Thứ Bảy'], [-1, 'Không có']].map(([v, l]) => h('option', { value: v, selected: Number(s.restDay) === v }, l)))))));

  // ---------- Giọng đọc ----------
  const voiceCard = h('div', { class: 'card' }, h('h2', null, '🔊 Giọng đọc & nhận dạng giọng nói'));
  root.append(h('div', { class: 'spacer' }), voiceCard);

  // Giọng AI Neural tự nhiên (edge-tts)
  const neuralOk = await detectNeuralTts(true);
  const voices = await zhVoices();
  const ownVoices = !aiOnly() || voices.length > 0; // chỉ hiện phần chọn giọng của máy khi được dùng tới
  const neuralBadge = h('div', { style: { marginBottom: '12px' }, 'aria-live': 'polite' });
  const paintNeural = (ok) => clear(neuralBadge).append(ok
    ? notice('ok', '🎙️', 'Đang đọc bằng giọng AI tự nhiên từ máy Mac này.')
    : aiOnly() && voices.length ? notice('ok', '🎙️', 'Đang đọc bằng giọng AI có sẵn của Microsoft Edge.')
    : notice('warn', '🔇', aiOnly() ? 'Chưa bật giọng AI nên chưa nghe được. Bấm Bật giọng AI và làm theo hướng dẫn. Chrome hỏi quyền truy cập mạng nội bộ thì chọn Cho phép.' : 'Điện thoại chưa chạy được máy đọc nên đang dùng giọng của máy.'));
  paintNeural(neuralOk);
  const nOpts = (cur, preferGender) => {
    const sorted = [...NEURAL_VOICES].sort((a, b) => (a.gender === preferGender ? -1 : 1) - (b.gender === preferGender ? -1 : 1));
    return sorted.map((v) => h('option', { value: v.id, selected: v.id === cur }, v.label));
  };
  const nf = h('select', { class: 'select', style: { width: '100%' } }, nOpts(s.neuralFemale || 'zh-CN-XiaoxiaoNeural', 'f'));
  const nm = h('select', { class: 'select', style: { width: '100%' } }, nOpts(s.neuralMale || 'zh-CN-YunxiNeural', 'm'));
  const nn = h('select', { class: 'select', style: { width: '100%' } }, nOpts(s.neuralNarrator || 'zh-CN-XiaoyiNeural', 'f'));
  const ttsUrl = h('input', { class: 'input', value: s.ttsServerUrl || '', placeholder: 'http://127.0.0.1:8000', onchange: () => saveNeural(), autocomplete: 'off', spellcheck: false });
  const saveNeural = () => setSettings({ neuralFemale: nf.value, neuralMale: nm.value, neuralNarrator: nn.value, ttsServerUrl: ttsUrl.value.trim() });
  [nf, nm, nn].forEach((x) => x.addEventListener('change', saveNeural));
  const testNeural = async (voiceId, text) => {
    stopSpeaking();
    try { await speak(text, { voice: voiceId }); } catch (e) { toast(e.message, 'err'); }
  };
  const nrow = (label, sel, text) => h('label', { class: 'field' }, h('span', null, label), h('div', { class: 'row', style: { flexWrap: 'nowrap' } }, sel, h('button', { class: 'btn sm', type: 'button', onclick: () => testNeural(sel.value, text) }, '▶ Thử')));
  const connect = async () => {
    let ok = await detectNeuralTts(true);
    if (ok) toast('Đã nối giọng AI', 'ok'); else ok = await neuralHelp();
    paintNeural(ok); neuralRows.hidden = !ok; neuralRows.style.display = ok ? '' : 'none';
  };
  const neuralRows = h('div', { class: 'grid c2', hidden: !neuralOk },
      nrow('Giọng nữ (女)', nf, '你好，我是小月！今天我们一起练习中文吧。'),
      nrow('Giọng nam (男)', nm, '你好，我是阿南，你今天忙吗？'),
      nrow('Giọng dẫn (旁白)', nn, '你好，我们开始上课吧。'),
      h('label', { class: 'field' }, h('span', null, 'Địa chỉ máy đọc'), ttsUrl));
  neuralRows.style.display = neuralOk ? '' : 'none';
  voiceCard.append(neuralBadge, neuralOk || !aiOnly() || voices.length ? null : h('div', { class: 'row', style: { marginBottom: '14px' } }, h('button', { class: 'btn primary', type: 'button', onclick: async (e) => { const b = e.currentTarget; await connect(); if ((await detectNeuralTts())) b.remove(); } }, 'Bật giọng AI')), neuralRows);

  // Giọng thầy giáo (Google)
  const tv = h('select', { class: 'select', style: { width: '100%', minWidth: 0 }, onchange: () => { setSettings({ teacherVoice: tv.value }); } }, GOOGLE_VOICES.map(([v, l]) => h('option', { value: v, selected: v === s.teacherVoice }, l)));
  const tvNote = h('div', { class: 'hint', 'aria-live': 'polite' }, 'Giọng Google có giới hạn số câu mỗi ngày với key miễn phí. Hết lượt thì thầy chỉ đọc câu tiếng Trung, bằng giọng dẫn.');
  const tryTeacher = async (e) => {
    const b = e.currentTarget, text = 'Chào em, hôm nay thầy trò mình học câu này nhé: 我们开始上课吧。 Em đọc theo thầy nào!'; b.disabled = true; stopSpeaking();
    const r = await speakTeacher(text);
    if (r === null) tvNote.textContent = 'Giọng Google đang hết lượt hoặc bận, tạm đọc câu tiếng Trung bằng giọng dẫn.';
    b.disabled = false;
    if (r === null) speak('我们开始上课吧。', { speaker: '旁白' }).catch((x) => toast(x.message, 'err'));
  };
  voiceCard.append(h('label', { class: 'field' }, h('span', null, 'Giọng thầy giáo'), h('div', { class: 'row', style: { flexWrap: 'nowrap' } }, tv, h('button', { class: 'btn sm', type: 'button', onclick: tryTeacher }, '▶ Thử')), tvNote));

  const support = h('div', { class: 'stack', style: { marginBottom: '14px' } },
    ttsSupported() ? null : notice('err', '🔇', 'Trình duyệt không hỗ trợ đọc văn bản. Hãy dùng Chrome, Edge hoặc Safari.'),
    recognitionSupported() ? null : notice('warn', '🎙', 'Trình duyệt chưa hỗ trợ nhận dạng giọng nói tiếng Trung. Dùng Google Chrome hoặc Microsoft Edge để luyện nói (vẫn có thể gõ câu trả lời).'),
    recorderSupported() ? null : notice('warn', '⏺', 'Trình duyệt không hỗ trợ ghi âm.'));
  voiceCard.append(support);
  if (!aiOnly() && !voices.length && ttsSupported()) voiceCard.append(notice('warn', '🈳', h('div', null, h('p', null, 'Máy chưa có giọng đọc tiếng Trung (zh-CN).'),
    h('ul', { class: 'small', style: { margin: 0, paddingLeft: '18px' } },
      h('li', null, 'Windows: Cài đặt → Thời gian & ngôn ngữ → Giọng nói → Thêm giọng → 中文(中华人民共和国).'),
      h('li', null, 'Android: Cài đặt → Hệ thống → Ngôn ngữ → Chuyển văn bản thành giọng nói → cài dữ liệu tiếng Trung.'),
      h('li', null, 'iPhone/Mac: Cài đặt → Trợ năng → Nội dung được đọc → Giọng nói → Tiếng Trung.'),
      h('li', null, 'Cách nhanh nhất: dùng Microsoft Edge (có sẵn giọng Xiaoxiao/Yunxi tự nhiên).')))));
  const opts = (cur) => [h('option', { value: '' }, 'Tự động'), ...voices.map((v) => h('option', { value: v.voiceURI, selected: v.voiceURI === cur || v.name === cur }, `${v.name} (${v.lang})${isPoor(v) ? ' · nghe cứng' : ''}`))];
  const vf = h('select', { class: 'select', style: { width: '100%' } }, opts(s.voiceFemale));
  const vm = h('select', { class: 'select', style: { width: '100%' } }, opts(s.voiceMale));
  const vn = h('select', { class: 'select', style: { width: '100%' } }, opts(s.voiceNarrator));
  const rate = h('input', { type: 'range', min: 0.5, max: 1.3, step: 0.05, value: s.rate ?? 0.9 });
  const rateLbl = h('span', null, `${s.rate ?? 0.9}×`);
  const pause = h('input', { type: 'range', min: 1, max: 5, step: 0.5, value: s.pauseSeconds ?? 2 });
  const pauseLbl = h('span', null, `${s.pauseSeconds ?? 2} giây`);
  const test = async (sp, text) => { try { await speak(text, { speaker: sp }); } catch (e) { toast(e.message, 'err'); } };
  const save = () => setSettings({ voiceFemale: vf.value, voiceMale: vm.value, voiceNarrator: vn.value, rate: Number(rate.value), pauseSeconds: Number(pause.value) });
  [vf, vm, vn].forEach((x) => x.addEventListener('change', save));
  rate.addEventListener('input', () => { rateLbl.textContent = `${rate.value}×`; save(); });
  pause.addEventListener('input', () => { pauseLbl.textContent = `${pause.value} giây`; save(); });
  const vrow = (label, sel, sp, text) => h('label', { class: 'field' }, h('span', null, label), h('div', { class: 'row', style: { flexWrap: 'nowrap' } }, sel, h('button', { class: 'btn sm', type: 'button', onclick: () => test(sp, text) }, '▶ Thử')));
  const sameNote = h('p', { class: 'hint' });
  if (ownVoices) voiceFor('男').then(async (m) => { const f = await voiceFor('女'); if (m.voice && f.voice && m.voice === f.voice) sameNote.textContent = 'Máy chỉ có 1 giọng tiếng Trung: giọng nam được giả lập bằng cách hạ cao độ.'; });
  voiceCard.append(h('div', { class: 'grid c2' },
    ownVoices && !neuralOk ? h('div', null, vrow('Giọng nữ (女)', vf, '女', '你好，我是小月。今天天气很好。'), vrow('Giọng nam (男)', vm, '男', '你好，我叫李明，很高兴认识你。'), vrow('Giọng dẫn (旁白)', vn, '旁白', '问：他们在哪儿？'), sameNote) : null,
    h('div', null,
      h('label', { class: 'field' }, h('span', null, 'Tốc độ đọc: ', rateLbl), rate),
      h('label', { class: 'field' }, h('span', null, 'Nghỉ giữa các lần nghe: ', pauseLbl), pause),
      h('label', { class: 'field' }, h('span', null, 'Hiển thị'),
        h('div', null, h('label', null, h('input', { type: 'checkbox', checked: s.showPinyin !== false, onchange: (e) => setSettings({ showPinyin: e.target.checked }) }), ' Hiện pinyin mặc định')),
        h('div', { style: { marginTop: '8px' } }, 'Giao diện: ', h('select', { class: 'select', onchange: (e) => setSettings({ theme: e.target.value }) },
          [['auto', 'Theo hệ thống'], ['light', 'Sáng'], ['dark', 'Tối']].map(([v, l]) => h('option', { value: v, selected: (s.theme || 'auto') === v }, l))))))));

  // Đổi giọng khi luyện
  if (neuralOk) voiceCard.append(h('div', { style: { marginTop: '18px' } }, h('label', null, h('input', { type: 'checkbox', checked: s.voiceMix !== false, onchange: (e) => setSettings({ voiceMix: e.target.checked }) }), ' ', h('strong', null, 'Đổi giọng khi luyện')), h('p', { class: 'hint' }, 'Mỗi từ, mỗi câu do một giọng AI khác đọc để tai quen nhiều người nói. Hội thoại và đề thi vẫn dùng ba giọng ở trên.')));
  else if (voices.length) {
    const pool = new Set((await mixPool()).map((v) => v.voiceURI));
    const saveMix = () => setSettings({ mixVoices: [...pool] });
    const box = h('div', { class: 'grid c3', style: { gap: '4px 16px' } }, voices.map((v) => h('div', { class: 'row', style: { flexWrap: 'nowrap', justifyContent: 'space-between' } },
      h('label', { class: 'small', style: { minWidth: 0 } }, h('input', { type: 'checkbox', checked: pool.has(v.voiceURI), onchange: (e) => {
        if (e.target.checked) pool.add(v.voiceURI); else if (pool.size === 1) { e.target.checked = true; toast('Phải giữ ít nhất một giọng.'); return; } else pool.delete(v.voiceURI);
        saveMix();
      } }), ` ${v.name.replace(/ \(Chinese.*/, '')}${quality(v) === 2 ? ' · Premium' : quality(v) === 1 ? ' · Enhanced' : ''}${isPoor(v) ? ' · nghe cứng' : ''}`),
      h('button', { class: 'btn sm ghost', type: 'button', onclick: () => { stopSpeaking(); speak('你好！今天天气很好，我们去吃饭吧。', { voice: v }).catch((e) => toast(e.message, 'err')); } }, '▶ Thử'))));
    voiceCard.append(h('div', { style: { marginTop: '18px' } }, h('label', null, h('input', { type: 'checkbox', checked: s.voiceMix !== false, onchange: (e) => { setSettings({ voiceMix: e.target.checked }); box.hidden = !e.target.checked; box.style.display = e.target.checked ? '' : 'none'; } }), ' ', h('strong', null, 'Đổi giọng khi luyện')),
      h('p', { class: 'hint' }, 'Mỗi từ, mỗi câu do một giọng khác đọc để tai quen nhiều người nói. Hội thoại và đề thi vẫn dùng ba giọng ở trên.'), box,
      h('details', { class: 'small', style: { marginTop: '10px' } }, h('summary', { style: { cursor: 'pointer' } }, 'Thêm giọng mới'), h('ul', { style: { paddingLeft: '18px' } }, h('li', null, 'Mac: Cài đặt hệ thống → Trợ năng → Nội dung được đọc → Giọng nói hệ thống → Quản lý giọng nói → Tiếng Trung (Trung Quốc đại lục). Chọn bản Premium hoặc Enhanced, tải xong thì thoát hẳn Chrome rồi mở lại.'), h('li', null, 'Microsoft Edge có sẵn nhiều giọng Trung tự nhiên, không cần tải.')))));
    if (s.voiceMix === false) box.style.display = 'none';
  }

  // ---------- Dữ liệu ----------
  const file = h('input', { type: 'file', accept: 'application/json,.json', hidden: true, onchange: async () => {
    const f = file.files[0]; if (!f) return;
    try { importAll(JSON.parse(await f.text())); toast('Đã nhập tiến độ. Đang tải lại…', 'ok'); setTimeout(() => location.reload(), 800); }
    catch (e) { toast(e.message || 'File không hợp lệ', 'err'); }
    file.value = '';
  } });
  root.append(h('div', { class: 'spacer' }), h('div', { class: 'card' },
    h('h2', null, '💾 Sao lưu dữ liệu'),
    syncBox(),
    h('p', { class: 'muted' }, 'Muốn giữ thêm một bản riêng thì bấm "Tải tệp sao lưu" để lưu về máy; khi cần thì bấm "Khôi phục từ tệp" và chọn tệp đó.'),
    h('div', { class: 'row' },
      h('button', { class: 'btn primary', onclick: downloadBackup }, '⬇ Tải tệp sao lưu'),
      h('button', { class: 'btn', onclick: () => file.click() }, '⬆ Khôi phục từ tệp'), file,
      h('span', { class: 'grow' }),
      h('button', { class: 'btn ghost danger', onclick: async () => {
        if (await confirmDialog('Xóa toàn bộ tiến độ?', 'Từ đã thuộc, lịch sử thi, bài shadowing tự thêm… sẽ bị xóa trên mọi máy đang đồng bộ. Lỡ tay thì lấy lại bằng bản sao theo ngày. Cài đặt và API key được giữ lại.', 'Xóa hết', true)) { clearAll({ keepSettings: true }); toast('Đã xóa tiến độ'); }
      } }, 'Xóa tiến độ'),
      h('button', { class: 'btn ghost danger', onclick: async () => {
        if (await confirmDialog('Xóa mọi dữ liệu?', 'Xóa cả cài đặt và API key trên trình duyệt này.', 'Xóa tất cả', true)) { clearAll(); toast('Đã xóa'); setTimeout(() => location.reload(), 600); }
      } }, 'Xóa tất cả'))));
}

function syncBox() {
  const line = h('span', { 'aria-live': 'polite' }), more = h('div', { style: { marginTop: '10px' } });
  const paint = (s) => { const t = s.saved ? new Date(s.saved).toLocaleString('vi-VN', { hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit' }) : '';
    line.textContent = { off: 'Chưa nối kho lưu, tiến độ chỉ nằm trên trình duyệt này.', wait: 'Đang chuẩn bị…', busy: 'Đang đồng bộ…', ok: `Đã lưu trên máy chủ${t ? ` lúc ${t}` : ''}. Mở máy khác là học tiếp được.`, err: `${s.msg || 'Chưa đồng bộ được.'} Bài học vẫn an toàn trong máy, web sẽ tự thử lại.` }[s.status]; };
  paint(syncState());
  const off = onSync((s) => { if (!line.isConnected) return off(); paint(s); });
  const sel = async () => {
    clear(more).append(h('span', { class: 'spinner' }));
    try {
      const days = await listBackups();
      clear(more).append(days.length ? h('div', { class: 'row' }, days.map((d) => h('button', { class: 'btn sm', onclick: async () => {
        if (!(await confirmDialog('Lấy lại bản này?', `Tiến độ trên mọi máy sẽ quay về bản cuối ngày ${d.split('-').reverse().join('/')}.`, 'Lấy lại', true))) return;
        try { await restoreBackup(d); toast('Đã lấy lại', 'ok'); setTimeout(() => location.reload(), 600); } catch (e) { toast(e.message, 'err'); }
      } }, d.split('-').reverse().join('/')))) : h('span', { class: 'small muted' }, 'Chưa có bản nào. Bản đầu tiên có từ ngày học thứ hai.'));
    } catch { clear(more).append(h('span', { class: 'small muted' }, 'Chưa kết nối được máy chủ.')); }
  };
  return h('div', { style: { marginBottom: '16px' } }, h('p', null, line), syncState().status === 'off' ? null : h('div', { class: 'row' }, h('button', { class: 'btn sm', onclick: () => syncNow() }, 'Đồng bộ ngay'), h('button', { class: 'btn sm ghost', onclick: sel }, 'Bản sao theo ngày')), more);
}

export function downloadBackup() {
  const data = exportAll();
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const a = h('a', { href: URL.createObjectURL(blob), download: `tieng-trung-khong-kho-${new Date().toISOString().slice(0, 10)}.json` });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
