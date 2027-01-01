// Đăng nhập Google và đồng bộ tiến độ qua Firebase (Auth + Firestore).
// Chỉ nạp SDK khi site/config.js có cấu hình. Không có cấu hình thì mọi hàm ở đây là rỗng
// và site chạy hoàn toàn bằng localStorage.

import { firebaseConfig as fileConfig } from "../config.js";

const SDK = "https://www.gstatic.com/firebasejs/13.1.0/";
const KEY = "lo-trinh-ai.firebase-config";

// Cấu hình lấy từ site/config.js; nếu file để trống thì lấy bản người dùng dán trên trang (lưu trong trình duyệt).
function savedConfig() {
  try { return JSON.parse(localStorage.getItem(KEY) || "null"); } catch { return null; }
}
const firebaseConfig = fileConfig || savedConfig();
export const configured = !!firebaseConfig;
export const configSource = fileConfig ? "file" : (firebaseConfig ? "browser" : null);
// Đăng nhập Google của Firebase chỉ chạy khi trang mở qua http(s), không chạy khi mở file trực tiếp.
export const webOrigin = location.protocol === "https:" || location.protocol === "http:";

// Nhận đoạn cấu hình copy từ Firebase console: JSON, hoặc đoạn mã "const firebaseConfig = { apiKey: "...", ... };".
export function parseConfig(text) {
  const a = text.indexOf("{"), b = text.lastIndexOf("}");
  if (a < 0 || b < a) throw new Error("Không thấy đoạn { ... } trong nội dung đã dán.");
  const body = text.slice(a, b + 1)
    .replace(/\/\/[^\n]*/g, "")
    .replace(/([{,]\s*)([A-Za-z_$][\w$]*)\s*:/g, '$1"$2":')
    .replace(/'([^'\\]*)'/g, '"$1"')
    .replace(/,\s*}/g, "}");
  let cfg;
  try { cfg = JSON.parse(body); } catch { throw new Error("Đoạn đã dán không đọc được thành cấu hình."); }
  const missing = ["apiKey", "authDomain", "projectId", "appId"].filter((k) => typeof cfg[k] !== "string" || !cfg[k]);
  if (missing.length) throw new Error(`Thiếu trường: ${missing.join(", ")}.`);
  return cfg;
}
export function saveConfig(cfg) { localStorage.setItem(KEY, JSON.stringify(cfg)); }
export function clearConfig() { localStorage.removeItem(KEY); }

let fb = null;          // các hàm của SDK sau khi nạp
let auth = null;
let db = null;
let currentUser = null;
let lastError = null;

export function user() { return currentUser; }
// Cho site/js/mat-khau.js dùng chung SDK đã nạp: { fb, auth } (auth là null khi chưa nạp xong hoặc chưa cấu hình).
export function sdk() { return { fb, auth }; }
export function error() { return lastError; }

export async function init(onUser) {
  if (!configured) return false;
  try {
    const [appMod, authMod, storeMod] = await Promise.all([
      import(SDK + "firebase-app.js"),
      import(SDK + "firebase-auth.js"),
      import(SDK + "firebase-firestore.js"),
    ]);
    fb = { ...authMod, ...storeMod };
    const app = appMod.initializeApp(firebaseConfig);
    auth = authMod.getAuth(app);
    auth.useDeviceLanguage();
    db = storeMod.getFirestore(app);
    authMod.getRedirectResult(auth).catch((e) => { lastError = e; });
    authMod.onAuthStateChanged(auth, (u) => {
      currentUser = u ? { uid: u.uid, name: u.displayName || u.email || "Tài khoản Google", email: u.email || "" } : null;
      onUser(currentUser);
    });
    return true;
  } catch (e) {
    lastError = e;
    return false;
  }
}

export async function signIn() {
  if (!auth) throw new Error("Chưa cấu hình đăng nhập");
  const provider = new fb.GoogleAuthProvider();
  try {
    await fb.signInWithPopup(auth, provider);
  } catch (e) {
    // Trình duyệt chặn cửa sổ bật lên (hay gặp trên máy tính bảng): chuyển sang đăng nhập bằng chuyển trang.
    const code = e && e.code ? e.code : "";
    if (code === "auth/popup-blocked" || code === "auth/operation-not-supported-in-this-environment") {
      await fb.signInWithRedirect(auth, provider);
      return;
    }
    if (code === "auth/popup-closed-by-user" || code === "auth/cancelled-popup-request") return;
    lastError = e;
    throw e;
  }
}

export async function signOut() {
  if (auth) await fb.signOut(auth);
}

function ref(uid) { return fb.doc(db, "progress", uid); }
// Bài làm (văn bản dài) để ở tài liệu riêng để tài liệu tiến độ không vượt giới hạn 1 MiB của Firestore.
function refAnswers(uid) { return fb.doc(db, "answers", uid); }

// Trả về state đã lưu trên tài khoản, hoặc null nếu chưa có.
export async function pull() {
  if (!currentUser) return null;
  const snap = await fb.getDoc(ref(currentUser.uid));
  if (!snap.exists()) return null;
  const data = snap.data();
  const state = data && typeof data.json === "string" ? JSON.parse(data.json) : null;
  if (!state) return null;
  try {
    const a = await fb.getDoc(refAnswers(currentUser.uid));
    const ad = a.exists() ? a.data() : null;
    if (ad && typeof ad.json === "string") state.answers = JSON.parse(ad.json);
  } catch { /* chưa có quyền hoặc chưa có tài liệu: giữ bài làm trên máy */ }
  return state;
}

export async function push(state) {
  if (!currentUser) return;
  const { answers, ...rest } = state;
  await fb.setDoc(ref(currentUser.uid), { json: JSON.stringify({ ...rest, answers: {} }), updatedAt: fb.serverTimestamp() });
  await fb.setDoc(refAnswers(currentUser.uid), { json: JSON.stringify(answers || {}), updatedAt: fb.serverTimestamp() });
}
