// Đăng nhập Google và đồng bộ tiến độ qua Firebase (Auth + Firestore).
// Chỉ nạp SDK khi site/config.js có cấu hình. Không có cấu hình thì mọi hàm ở đây là rỗng
// và site chạy hoàn toàn bằng localStorage.

import { firebaseConfig } from "../config.js";

const SDK = "https://www.gstatic.com/firebasejs/13.1.0/";
export const configured = !!firebaseConfig;

let fb = null;          // các hàm của SDK sau khi nạp
let auth = null;
let db = null;
let currentUser = null;
let lastError = null;

export function user() { return currentUser; }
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

// Trả về state đã lưu trên tài khoản, hoặc null nếu chưa có.
export async function pull() {
  if (!currentUser) return null;
  const snap = await fb.getDoc(ref(currentUser.uid));
  if (!snap.exists()) return null;
  const data = snap.data();
  return data && typeof data.json === "string" ? JSON.parse(data.json) : null;
}

export async function push(state) {
  if (!currentUser) return;
  await fb.setDoc(ref(currentUser.uid), { json: JSON.stringify(state), updatedAt: fb.serverTimestamp() });
}
