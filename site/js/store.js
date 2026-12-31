// Tiến độ học: lưu ở localStorage, gộp được với bản trên tài khoản.
// Mỗi mục là [giá trị 0|1, thời điểm ms] để lần sửa sau cùng thắng khi gộp hai máy.

const KEY = "lo-trinh-ai.tien-do.v1"; // gitleaks:allow (tên khoá localStorage, không phải bí mật)
const listeners = new Set();

export function emptyState() {
  return { v: 1, lessons: {}, exercises: {}, branches: {}, contests: {}, quizzes: {}, last: null };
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
