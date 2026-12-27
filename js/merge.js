// Gộp dữ liệu học của hai máy. base = bản lần đồng bộ trước, nhờ nó biết bên nào vừa thêm, bên nào vừa xóa.
const plain = (x) => !!x && typeof x === 'object' && !Array.isArray(x);
const S = (x) => JSON.stringify(x, (k, v) => (plain(v) ? Object.fromEntries(Object.keys(v).sort().map((q) => [q, v[q]])) : v));
export const equal = (a, b) => a === b || S(a) === S(b);
const when = (x) => Number(x?.last || x?.at || x?.due || 0);

export function merge3(base, mine, theirs, path = []) {
  if (equal(mine, theirs)) return mine;
  if (equal(mine, base)) return theirs;
  if (equal(theirs, base)) return mine;
  if (mine === undefined) return theirs; // một bên xóa, một bên sửa → giữ phần đã học
  if (theirs === undefined) return mine;
  if (Array.isArray(mine) && Array.isArray(theirs)) return mergeList(Array.isArray(base) ? base : [], mine, theirs);
  if (plain(mine) && plain(theirs)) {
    const top = path[0], n = path.length;
    if (top === 'streak') return mine.last === theirs.last ? (mine.days >= theirs.days ? mine : theirs) : mine.last > theirs.last ? mine : theirs;
    if (n === 2 && (top === 'vocab' || top === 'chars')) return when(mine) >= when(theirs) ? mine : theirs; // một từ: lần ôn sau cùng
    if (n >= 2 && 'at' in mine && 'at' in theirs) { // một việc đã xong: điểm cao hơn, bằng nhau thì lần sau
      if (mine.score != null && theirs.score != null && mine.score !== theirs.score) return mine.score > theirs.score ? mine : theirs;
      return when(mine) >= when(theirs) ? mine : theirs;
    }
    if (n === 2 && top === 'daily') { // cùng một ngày: lấy bài của máy đã học nhiều hơn, gộp các việc đã xong
      const count = (d) => Object.keys(d.tasks || {}).length;
      return { ...(count(mine) > count(theirs) ? mine : theirs), tasks: merge3(base?.tasks, mine.tasks || {}, theirs.tasks || {}, [...path, 'tasks']) };
    }
    const out = {};
    for (const k of new Set([...Object.keys(theirs), ...Object.keys(mine)])) {
      const v = merge3(plain(base) ? base[k] : undefined, mine[k], theirs[k], [...path, k]);
      if (v !== undefined) out[k] = v;
    }
    return out;
  }
  if (typeof mine === 'number' && typeof theirs === 'number' && path[0] === 'chat') return mine + theirs - (Number(base) || 0);
  return mine;
}
// Danh sách lịch sử: giữ mục của cả hai máy, bỏ mục mà một bên đã xóa, mới nhất đứng trước
function mergeList(base, mine, theirs) {
  const B = new Set(base.map(S)), M = new Set(mine.map(S)), T = new Set(theirs.map(S));
  const out = [], seen = new Set();
  for (const x of [...mine, ...theirs]) { const s = S(x); if (seen.has(s)) continue; seen.add(s); if (B.has(s) && !(M.has(s) && T.has(s))) continue; out.push(x); }
  if (out.length && out.every((x) => plain(x) && x.date)) out.sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));
  return out;
}
