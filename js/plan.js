// Kế hoạch từng ngày: chọn từ mới, việc phải làm, chuyển phần chưa đạt sang hôm sau.
// Lưu ở progress.daily["YYYY-MM-DD"] (giờ máy).
import { getProgress, updateProgress, dayKey } from './storage.js';
import { getSettings } from './settings.js';
import { shuffle } from './ui.js';

export const PASS = 80;
export const TONE_DAYS = 7;
// Khóa thanh điệu đang tắt. Đổi thành true và thêm lại mục trong NAV (app.js) để bật.
export const TONE_COURSE = false;

export const today = () => getProgress().daily[dayKey()] || null;
export function nextToneDay(p = getProgress()) {
  if (!TONE_COURSE) return null;
  for (let d = 1; d <= TONE_DAYS; d++) if (!p.tones.days[d]?.pass) return d;
  return null;
}

// Bài học soạn sẵn: số bài của mỗi cấp, mỗi bài 3 phần, mỗi buổi học một phần
export const LESSONS = { 1: 15, 2: 15, 3: 18, 4: 20, 5: 20, 6: 20 };
export const LESSON_PARTS = ['Ngữ pháp', 'Hội thoại', 'Bài tập'];
export const lessonKey = (level, id) => `${level}-${id}`;
export function nextLesson(level, p = getProgress()) {
  for (let id = 1; id <= (LESSONS[level] || 0); id++) for (let part = 1; part <= 3; part++) if (!p.lessons[lessonKey(level, id)]?.[part]) return { id, part };
  return null;
}
// ---------- Nhắc ôn bài cũ: 1 → 3 → 7 → 14 → 30 ngày sau khi học xong cả 3 phần ----------
const REVIEW_DAYS = [1, 3, 7, 14, 30];
export function reviewDue(level, p = getProgress(), now = Date.now()) {
  const out = [];
  for (let id = 1; id <= (LESSONS[level] || 0); id++) {
    const L = p.lessons[lessonKey(level, id)];
    if (!L || ![1, 2, 3].every((k) => L[k])) continue;
    const n = Math.min(L.review?.n || 0, REVIEW_DAYS.length - 1);
    const from = new Date(L.review?.at || Math.max(L[1].at || 0, L[2].at || 0, L[3].at || 0));
    const due = new Date(from.getFullYear(), from.getMonth(), from.getDate() + REVIEW_DAYS[n]).getTime();
    if (due <= now) out.push({ id, due, n });
  }
  return out.sort((a, b) => a.due - b.due || a.id - b.id);
}
// Ôn đạt thì giãn sang mốc xa hơn, chưa đạt thì mai ôn lại
export function markReviewed(level, ids, score) {
  updateProgress((p) => {
    for (const id of ids) {
      const L = p.lessons[lessonKey(level, id)];
      if (L) L.review = { at: Date.now(), n: score >= PASS ? Math.min((L.review?.n || 0) + 1, REVIEW_DAYS.length - 1) : 0 };
    }
  });
}

// Lưu kết quả một phần bài học. Đúng phần của buổi hôm nay thì đánh dấu luôn trong Hôm nay.
export function finishLesson(level, id, part, data = {}) {
  updateProgress((p) => {
    const L = (p.lessons[lessonKey(level, id)] ||= {});
    const old = L[part]?.score;
    L[part] = { at: Date.now(), ...data, ...(old != null && data.score != null ? { score: Math.max(old, data.score) } : {}) };
  });
  const d = today();
  if (d?.lesson && d.level === String(level) && d.lesson.id === Number(id) && d.lesson.part === Number(part)) completeTask('lesson', data);
}

// Tạo bài cho hôm nay nếu chưa có. words: từ trong đề cương của cấp đang học.
export function ensureDay(level, words) {
  const key = dayKey();
  const p0 = getProgress();
  const cur = p0.daily[key];
  // Đổi cấp khi chưa làm gì thì soạn lại, đã làm rồi thì giữ nguyên bài của hôm nay
  // Bài soạn lúc còn khóa thanh điệu chỉ có nửa số từ: chưa học gì thì soạn lại
  const stale = cur?.tone && !TONE_COURSE;
  if (cur && ((cur.level === String(level) && !stale) || Object.keys(cur.tasks).length)) {
    // Buổi tạo trước khi có mục Bài học thì gắn thêm bài học
    if (cur.lesson === undefined && !cur.rest) { cur.lesson = nextLesson(cur.level, p0); updateProgress((p) => { p.daily[key].lesson = cur.lesson; }, { streak: false }); }
    return stale ? { ...cur, tone: null } : cur;
  }
  const s = getSettings();
  const prevKey = Object.keys(p0.daily).filter((k) => k < key).sort().pop();
  const prev = prevKey ? p0.daily[prevKey] : null;
  const n = prev ? prev.n + 1 : 1;
  const rest = n > 1 && new Date().getDay() === Number(s.restDay);
  const tone = nextToneDay(p0);
  const per = Math.max(2, Number(s.wordsPerDay) || 8);
  const fresh = (w) => !p0.vocab[w.id]?.reviews && !p0.vocab[w.id]?.known;
  const pick = rest ? [] : words.filter(fresh).slice(0, tone ? Math.max(4, Math.ceil(per / 2)) : per).map((w) => w.id);
  // Đã học từ hôm trước mà chưa kiểm tra, hoặc dưới 80 điểm → củng cố hôm nay
  let carry = [];
  if (prev?.tasks.new) {
    const t = prev.tasks.test;
    if (!t) carry = [...prev.words, ...prev.carry];
    else if (t.score < PASS) carry = t.miss?.length ? t.miss : prev.words;
  } else if (prev?.carry.length && !(prev.tasks.test?.score >= PASS)) carry = prev.carry;
  carry = [...new Set(carry)].filter((id) => !pick.includes(id)).slice(0, 16);
  const week = rest ? Object.keys(p0.daily).filter((k) => k < key).sort().slice(-7).flatMap((k) => (p0.daily[k].tasks.new ? p0.daily[k].words : [])) : [];
  const day = { n, level: String(level), words: pick, carry, week: [...new Set(week)], tone, rest, lesson: rest ? null : nextLesson(String(level), p0), tasks: {} };
  // Ghi thẳng, chưa tính là đã học nên không tăng chuỗi ngày
  updateProgress((p) => {
    p.daily[key] = day;
    const keys = Object.keys(p.daily).sort();
    for (const k of keys.slice(0, Math.max(0, keys.length - 120))) delete p.daily[k];
  }, { streak: false });
  return day;
}

// Đánh dấu xong một việc. Làm lại thì giữ điểm cao hơn.
export function completeTask(key, data = {}) {
  updateProgress((p) => {
    const d = p.daily[dayKey()];
    if (!d) return;
    const old = d.tasks[key];
    if (old?.score != null && data.score != null && old.score > data.score) return;
    d.tasks[key] = { at: Date.now(), ...data };
  });
}
export function undoTask(key) { updateProgress((p) => { const d = p.daily[dayKey()]; if (d) delete d.tasks[key]; }); }

export const planIds = (d = today()) => (d ? [...new Set([...d.words, ...d.carry, ...d.week])] : []);
export function planPool(words) {
  const by = new Map(words.map((w) => [w.id, w]));
  return planIds().map((id) => by.get(id)).filter(Boolean);
}

// Câu cho hôm nay: câu của từ trong bài, ưu tiên câu không có từ quá cấp.
// Thiếu thì thêm câu của những từ đã học, cuối cùng mới lấy câu cùng cấp.
export function pickSentences(all, ids, level, count, known = {}) {
  const lv = Number(level) || 7;
  const inPlan = new Set(ids);
  const rank = (s) => (inPlan.has(s.w) ? 0 : known[s.w]?.reviews ? 1 : 2) * 2 + (s.max > lv ? 1 : 0);
  return shuffle(all).map((s) => [rank(s), s]).sort((a, b) => a[0] - b[0]).slice(0, count).map(([, s]) => s);
}

export function tasksFor(d, { due }) {
  const T = [];
  const add = (block, key, title, desc, min, href, need = true) => { if (need) T.push({ block, key, title, desc, min, href }); };
  const learn = d.words.length + d.carry.length + d.week.length > 0;
  const m = d.rest ? { review: 25, shadow: 15, reflex: 20, write: 10, test: 20 } : d.tone ? { review: 10, tone: 20, new: 15, shadow: 15, reflex: 10, write: 10, test: 10 } : d.lesson ? { review: 10, new: 20, lesson: 20, shadow: 10, reflex: 10, write: 10, test: 10 } : { review: 15, new: 25, shadow: 15, reflex: 15, write: 10, test: 10 };
  add('Ôn lại', 'review', 'Ôn từ đến hạn', `${due} từ cần ôn`, m.review, '#/today/review', due > 0 || !!d.tasks.review);
  add('Mới', 'tone', `Thanh điệu ngày ${d.tone}/${TONE_DAYS}`, 'Nghe và phân biệt thanh', m.tone || 20, `#/tones/${d.tone}`, !!d.tone && !d.rest);
  add('Mới', 'new', `${d.words.length} từ mới`, 'Xem nghĩa, nghe, rồi tự nhớ lại', m.new, '#/today/new', d.words.length > 0);
  add('Mới', 'lesson', d.lesson ? `Bài ${d.lesson.id}: ${LESSON_PARTS[d.lesson.part - 1]}` : '', ['Đọc giải thích, nghe câu mẫu', 'Nghe, hiểu, rồi đóng vai', 'Làm bài tập, chấm ngay'][(d.lesson?.part || 1) - 1], m.lesson, `#/lessons/${d.lesson?.id}/${d.lesson?.part}`, !!d.lesson);
  add('Củng cố', 'shadow', 'Nghe và nhại theo', 'Câu của các từ trong bài', m.shadow, '#/today/shadow', learn);
  add('Củng cố', 'reflex', 'Phản xạ câu', 'Nhìn tiếng Việt, dựng câu tiếng Trung', m.reflex, '#/reflex?src=plan', learn);
  // Buổi lẻ tập gõ, buổi chẵn nghe chép: cùng luyện gõ nên thay phiên cho khỏi dài thêm
  if (d.n % 2) add('Củng cố', 'write', 'Tập gõ', 'Gõ pinyin, chọn đúng chữ', m.write, '#/typing?src=plan', learn);
  else add('Củng cố', 'write', 'Nghe chép chính tả', 'Nghe câu rồi gõ lại', m.write, '#/dictation?src=plan', learn);
  add('Củng cố', 'test', d.rest ? 'Kiểm tra cả tuần' : 'Kiểm tra cuối buổi', `Đạt từ ${PASS} điểm`, m.test, '#/ai-check?src=plan', learn);
  return T;
}

// Ngày dự kiến học hết từ của các cấp, theo nhịp hiện tại
export function forecast(remaining) {
  const s = getSettings();
  const per = Math.max(2, Number(s.wordsPerDay) || 8);
  const perWeek = per * (Number(s.restDay) >= 0 ? 6 : 7);
  const d = new Date();
  d.setDate(d.getDate() + Math.ceil((remaining / perWeek) * 7));
  return d;
}
