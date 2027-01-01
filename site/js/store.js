// Tiến độ học: lưu ở localStorage, gộp được với bản trên tài khoản.
// Mỗi mục là [giá trị 0|1, thời điểm ms] để lần sửa sau cùng thắng khi gộp hai máy.

const KEY = "lo-trinh-ai.tien-do.v1"; // gitleaks:allow (tên khoá localStorage, không phải bí mật)
const listeners = new Set();

export function emptyState() {
  return { v: 1, lessons: {}, exercises: {}, branches: {}, contests: {}, quizzes: {}, answers: {}, grades: {}, last: null };
}

function read() {
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) return emptyState();
    return normalize(JSON.parse(raw));
  } catch {
    return emptyState();
  }
}

export function normalize(obj) {
  const s = emptyState();
  if (!obj || typeof obj !== "object") return s;
  for (const kind of ["lessons", "exercises", "branches", "contests"]) {
    for (const [id, entry] of Object.entries(obj[kind] || {})) {
      if (Array.isArray(entry) && entry.length === 2 && Number.isFinite(entry[1])) s[kind][id] = [entry[0] ? 1 : 0, entry[1]];
    }
  }
  for (const [id, q] of Object.entries(obj.quizzes || {})) {
    if (q && Number.isFinite(q.score) && Number.isFinite(q.total) && Number.isFinite(q.ts)) s.quizzes[id] = { score: q.score, total: q.total, ts: q.ts };
  }
  // Bài làm tự luận và mã: [văn bản, thời điểm]. Giới hạn 20 000 ký tự mỗi bài để bản lưu không phình.
  for (const [id, a] of Object.entries(obj.answers || {})) {
    if (Array.isArray(a) && typeof a[0] === "string" && Number.isFinite(a[1])) s.answers[id] = [a[0].slice(0, 20000), a[1]];
  }
  // Kết quả chấm bằng mã: điểm, tổng, ngưỡng đạt, tiêu chí đã tự xác nhận, thời điểm.
  for (const [id, g] of Object.entries(obj.grades || {})) {
    if (g && Number.isFinite(g.score) && Number.isFinite(g.total) && Number.isFinite(g.ts)) {
      s.grades[id] = { score: g.score, total: g.total, pass: Number.isFinite(g.pass) ? g.pass : Math.round(g.total * 0.6 * 100) / 100, ok: Array.isArray(g.ok) ? g.ok.map(Number) : [], ts: g.ts };
    }
  }
  if (Array.isArray(obj.last) && typeof obj.last[0] === "string" && Number.isFinite(obj.last[1])) s.last = [obj.last[0], obj.last[1]];
  return s;
}

let state = read();

function persist() {
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* trình duyệt chặn lưu: vẫn dùng được trong phiên */ }
}

function emit(origin) {
  for (const fn of listeners) fn(state, origin);
}

export function onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }
export function getState() { return state; }

export function isOn(kind, id) {
  const entry = state[kind][id];
  return !!(entry && entry[0]);
}

export function setOn(kind, id, value) {
  state[kind][id] = [value ? 1 : 0, Date.now()];
  persist();
  emit("local");
}

export function setQuiz(moduleId, score, total) {
  state.quizzes[moduleId] = { score, total, ts: Date.now() };
  persist();
  emit("local");
}

export function getAnswer(exId) {
  const a = state.answers[exId];
  return a ? a[0] : "";
}

export function setAnswer(exId, text) {
  const cur = state.answers[exId];
  if (cur && cur[0] === text) return;
  state.answers[exId] = [String(text).slice(0, 20000), Date.now()];
  persist();
  emit("local");
}

export function getGrade(exId) { return state.grades[exId] || null; }

export function setGrade(exId, grade) {
  state.grades[exId] = { score: grade.score, total: grade.total, pass: grade.pass, ok: grade.ok || [], ts: Date.now() };
  persist();
  emit("local");
}

export function setLast(lessonId) {
  if (state.last && state.last[0] === lessonId) return;
  state.last = [lessonId, Date.now()];
  persist();
  emit("local");
}

// Gộp hai bản: với từng mục, bản có thời điểm mới hơn thắng.
export function merge(a, b) {
  const out = emptyState();
  for (const kind of ["lessons", "exercises", "branches", "contests"]) {
    const ids = new Set([...Object.keys(a[kind]), ...Object.keys(b[kind])]);
    for (const id of ids) {
      const x = a[kind][id], y = b[kind][id];
      out[kind][id] = !y || (x && x[1] >= y[1]) ? x : y;
    }
  }
  const qids = new Set([...Object.keys(a.quizzes), ...Object.keys(b.quizzes)]);
  for (const id of qids) {
    const x = a.quizzes[id], y = b.quizzes[id];
    out.quizzes[id] = !y || (x && x.ts >= y.ts) ? x : y;
  }
  for (const id of new Set([...Object.keys(a.answers), ...Object.keys(b.answers)])) {
    const x = a.answers[id], y = b.answers[id];
    out.answers[id] = !y || (x && x[1] >= y[1]) ? x : y;
  }
  for (const id of new Set([...Object.keys(a.grades), ...Object.keys(b.grades)])) {
    const x = a.grades[id], y = b.grades[id];
    out.grades[id] = !y || (x && x.ts >= y.ts) ? x : y;
  }
  out.last = !b.last || (a.last && a.last[1] >= b.last[1]) ? a.last : b.last;
  return out;
}

export function replaceState(next, origin) {
  state = normalize(next);
  persist();
  emit(origin || "replace");
}

export function mergeIn(remote, origin) {
  replaceState(merge(state, normalize(remote)), origin || "merge");
  return state;
}

export function exportJson() {
  return JSON.stringify({ app: "lo-trinh-ai", exportedAt: new Date().toISOString(), state }, null, 2);
}

export function importJson(text) {
  const parsed = JSON.parse(text);
  if (!parsed || parsed.app !== "lo-trinh-ai" || !parsed.state) throw new Error("File không phải bản sao lưu của trang này");
  mergeIn(parsed.state, "import");
}

export function clearAll() {
  state = emptyState();
  persist();
  emit("clear");
}
