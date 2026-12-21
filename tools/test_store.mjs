// Kiểm thử logic gộp tiến độ giữa hai máy (site/js/store.js) bằng Node, không cần trình duyệt.
// Dùng: node tools/test_store.mjs
import assert from "node:assert/strict";

const memory = new Map();
globalThis.localStorage = {
  getItem: (k) => (memory.has(k) ? memory.get(k) : null),
  setItem: (k, v) => memory.set(k, String(v)),
};

const store = await import("../site/js/store.js");

// 1. Hai máy đánh dấu các bài khác nhau: gộp lại phải có cả hai.
const pc = store.emptyState();
pc.lessons["K1-B01"] = [1, 1000];
const tablet = store.emptyState();
tablet.lessons["K1-B02"] = [1, 2000];
let merged = store.merge(pc, tablet);
assert.deepEqual(Object.keys(merged.lessons).sort(), ["K1-B01", "K1-B02"]);

// 2. Bỏ đánh dấu ở máy sửa sau phải thắng bản đánh dấu cũ.
const older = store.emptyState();
older.lessons["K1-B03"] = [1, 1000];
const newer = store.emptyState();
newer.lessons["K1-B03"] = [0, 5000];
assert.equal(store.merge(older, newer).lessons["K1-B03"][0], 0);
assert.equal(store.merge(newer, older).lessons["K1-B03"][0], 0);

// 3. Điểm kiểm tra, nhánh đã chọn và bài xem gần nhất: bản mới hơn thắng.
const a = store.emptyState();
a.quizzes.K1 = { score: 6, total: 10, ts: 100 };
a.branches.R4 = [1, 100];
a.last = ["K1-B05", 100];
const b = store.emptyState();
b.quizzes.K1 = { score: 9, total: 10, ts: 200 };
b.branches.R4 = [0, 50];
b.last = ["K1-B07", 300];
merged = store.merge(a, b);
assert.equal(merged.quizzes.K1.score, 9);
assert.equal(merged.branches.R4[0], 1);
assert.equal(merged.last[0], "K1-B07");

// 4. Dữ liệu hỏng bị loại khi chuẩn hoá, không làm vỡ state.
const cleaned = store.normalize({ lessons: { x: "bad", y: [1, 5] }, quizzes: { K1: { score: "a" } }, last: 7 });
assert.deepEqual(cleaned.lessons, { y: [1, 5] });
assert.deepEqual(cleaned.quizzes, {});
assert.equal(cleaned.last, null);

// 5. Ghi, xuất, xoá, nạp lại.
store.setOn("lessons", "K1-B01", true);
store.setQuiz("K1", 8, 10);
const backup = store.exportJson();
store.clearAll();
assert.equal(store.isOn("lessons", "K1-B01"), false);
store.importJson(backup);
assert.equal(store.isOn("lessons", "K1-B01"), true);
assert.equal(store.getState().quizzes.K1.score, 8);
assert.throws(() => store.importJson('{"app":"khac"}'));

console.log("OK");
