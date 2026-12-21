// Đọc dữ liệu khoá học từ các file JSON. Thêm module mới chỉ cần thêm file, không sửa mã.
// Khi chạy từ gốc dự án, content/ nằm cạnh site/ (content-base là ../content/); bản build đặt nó bên trong.

let base = null;
let indexPromise = null;
const moduleCache = new Map();
const textCache = new Map();

async function locate() {
  // Vị trí thư mục content/ khai báo trong thẻ <meta name="content-base"> của index.html.
  const meta = document.querySelector('meta[name="content-base"]');
  base = meta ? meta.content : "content/";
  const res = await fetch(base + "index.json", { cache: "no-cache" });
  if (!res.ok) throw new Error(`Không đọc được ${base}index.json (HTTP ${res.status}). Hãy mở trang qua một máy chủ tĩnh chạy ở thư mục gốc dự án.`);
  return res.json();
}

export function getIndex() {
  if (!indexPromise) indexPromise = locate();
  return indexPromise;
}

// Trả về dữ liệu module đã soạn, hoặc null nếu module chưa có file.
export async function getModule(id) {
  await getIndex();
  if (!moduleCache.has(id)) {
    moduleCache.set(id, fetch(`${base}modules/${encodeURIComponent(id)}.json`, { cache: "no-cache" })
      .then((res) => (res.ok ? res.json() : null))
      .catch(() => null));
  }
  return moduleCache.get(id);
}

// solutionFile có dạng "content/solutions/K1-B01/e1.py"
export async function getSolutionCode(solutionFile) {
  await getIndex();
  const rel = solutionFile.replace(/^content\//, "");
  if (!textCache.has(rel)) {
    textCache.set(rel, fetch(base + rel).then((res) => (res.ok ? res.text() : null)).catch(() => null));
  }
  return textCache.get(rel);
}

// File dữ liệu phụ nằm cạnh index.json: "contests" (cuộc thi), "guide" (hướng dẫn học). Trả về null nếu chưa có.
const extraCache = new Map();
export async function getExtra(name) {
  await getIndex();
  if (!extraCache.has(name)) {
    extraCache.set(name, fetch(`${base}${name}.json`, { cache: "no-cache" }).then((res) => (res.ok ? res.json() : null)).catch(() => null));
  }
  return extraCache.get(name);
}
