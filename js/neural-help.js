// Cửa sổ hướng dẫn bật máy đọc (server.py) khi web không nối được. Máy đọc chạy lên là cửa sổ tự đóng.
import { h, modal, toast } from './ui.js';
import { aiOnly, aiVoiceReady, detectNeuralTts, onNeedVoice } from './tts.js';

const COMMAND = 'bash ~/.gemini/antigravity/scratch/chinese/start_local.command';
const SEEN = 'ttkk:nhac-may-doc';
let open = false;

export async function neuralHelp() {
  if (open) return false;
  open = true;
  let timer = 0;
  const ok = await modal((close) => {
    const status = h('p', { class: 'small muted', 'aria-live': 'polite', style: { margin: '12px 0' } }, 'Đang chờ máy đọc bật lên…');
    const copy = async () => {
      try { await navigator.clipboard.writeText(COMMAND); toast('Đã chép lệnh', 'ok'); } catch { toast('Chưa chép được, hãy bôi đen rồi bấm Cmd+C', 'err'); }
    };
    const check = async () => {
      const ready = await detectNeuralTts(true);
      if (!open) return;
      if (ready) close(true); else timer = setTimeout(check, 3000);
    };
    timer = setTimeout(check, 3000);
    return h('div', null,
      h('h2', { style: { marginTop: 0 } }, 'Cần bật giọng AI để nghe'),
      h('ol', { style: { margin: '0 0 12px', paddingLeft: '20px', lineHeight: 1.8 } },
        h('li', null, 'Mở Terminal: bấm Cmd + Space, gõ Terminal, Enter.'),
        h('li', null, 'Dán lệnh dưới đây rồi Enter. Để nguyên cửa sổ Terminal.')),
      h('pre', { class: 'card flat', style: { margin: 0, padding: '12px', whiteSpace: 'pre-wrap', wordBreak: 'break-all', userSelect: 'all', fontSize: '.88rem' } }, COMMAND),
      status,
      h('div', { class: 'row' },
        h('button', { class: 'btn primary', type: 'button', onclick: copy }, 'Chép lệnh'),
        h('button', { class: 'btn', type: 'button', onclick: () => close(null) }, 'Để sau')),
      h('p', { class: 'small muted', style: { margin: '14px 0 0' } }, 'Không muốn cài? Mở web này bằng Microsoft Edge, trong đó có sẵn giọng AI.'));
  });
  clearTimeout(timer);
  open = false;
  if (ok) toast('Đã nối giọng AI', 'ok');
  return !!ok;
}

// Lúc mở web trên máy tính mà chưa có giọng AI: nhắc một lần mỗi phiên. Sau đó bấm nghe ở đâu thì hiện ở đó.
onNeedVoice(neuralHelp);
export async function remindNeural() {
  if (!aiOnly() || await aiVoiceReady(true)) return;
  try { if (sessionStorage.getItem(SEEN)) return; sessionStorage.setItem(SEEN, '1'); } catch { /* vẫn nhắc */ }
  neuralHelp();
}
