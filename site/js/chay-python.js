// Chạy mã Python của người học ngay trong trình duyệt bằng Pyodide (CPython biên dịch sang WebAssembly),
// trong một Web Worker để có thể ngắt khi mã chạy quá lâu. Pyodide tải từ CDN jsDelivr khi bấm Chạy mã lần đầu
// (khoảng 10 MB, tải một lần rồi trình duyệt giữ trong cache). Không gửi mã đi đâu ngoài máy người học.

const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js";
const TIME_LIMIT_MS = 20000;

const WORKER_SRC = `
importScripts(${JSON.stringify(PYODIDE)});
let ready = null;
function boot() {
  if (!ready) ready = loadPyodide().then(async (py) => {
    await py.loadPackage(["numpy"]).catch(() => {});
    return py;
  });
  return ready;
}
self.onmessage = async (e) => {
  const { id, code, stdin } = e.data;
  try {
    const py = await boot();
    let out = "", err = "";
    py.setStdout({ batched: (s) => { out += s + "\\n"; } });
    py.setStderr({ batched: (s) => { err += s + "\\n"; } });
    const lines = String(stdin || "").split("\\n");
    py.setStdin({ stdin: () => (lines.length ? lines.shift() : null) });
    let error = null;
    try { await py.runPythonAsync(code); } catch (ex) { error = String(ex && ex.message || ex); }
    self.postMessage({ id, stdout: out.slice(0, 20000), stderr: err.slice(0, 5000), error });
  } catch (ex) {
    self.postMessage({ id, stdout: "", stderr: "", error: "Không nạp được Pyodide: " + String(ex && ex.message || ex) });
  }
};
`;

let worker = null;
let seq = 0;

function spawn() {
  const blob = new Blob([WORKER_SRC], { type: "application/javascript" });
  worker = new Worker(URL.createObjectURL(blob));
  return worker;
}

export function available() {
  return typeof Worker !== "undefined" && typeof Blob !== "undefined";
}

/** Chạy mã; trả về { stdout, stderr, error }. Quá thời hạn thì huỷ worker và báo lỗi. */
export function runPython(code, stdin, onStatus) {
  return new Promise((resolve) => {
    if (!available()) { resolve({ stdout: "", stderr: "", error: "Trình duyệt không hỗ trợ Web Worker." }); return; }
    const first = !worker;
    const w = worker || spawn();
    const id = ++seq;
    let done = false;
    const timer = setTimeout(() => {
      if (done) return;
      done = true;
      try { w.terminate(); } catch { /* bỏ qua */ }
      worker = null;
      resolve({ stdout: "", stderr: "", error: `Mã chạy quá ${TIME_LIMIT_MS / 1000} giây nên bị dừng (có thể lặp vô hạn).` });
    }, TIME_LIMIT_MS + (first ? 90000 : 0)); // lần đầu cộng thêm thời gian tải Pyodide
    const handler = (e) => {
      if (e.data.id !== id || done) return;
      done = true;
      clearTimeout(timer);
      w.removeEventListener("message", handler);
      resolve(e.data);
    };
    w.addEventListener("message", handler);
    w.addEventListener("error", () => {
      if (done) return;
      done = true; clearTimeout(timer); worker = null;
      resolve({ stdout: "", stderr: "", error: "Không nạp được Pyodide (mạng hoặc trình duyệt chặn)." });
    }, { once: true });
    if (onStatus) onStatus(first ? "Đang tải Python (lần đầu, khoảng 10 MB)…" : "Đang chạy…");
    w.postMessage({ id, code, stdin });
  });
}
