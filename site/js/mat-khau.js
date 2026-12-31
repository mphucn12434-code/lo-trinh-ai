// Đăng nhập bằng email + mật khẩu và đổi mật khẩu khi quên (Firebase Auth).
// Cần trong cloud.js:  export function sdk() { return { fb, auth }; }
// Cần trong app.js:    cloud.init(onUser).then((ok) => ok && xuLyLinkDatLai(cloud.sdk()));
// Nút "Dùng email" trong hộp thoại đăng nhập:  onclick: () => moHopEmail(cloud.sdk())

const TOI_THIEU = 8;

const LOI = {
  "auth/invalid-email": "Email chưa đúng.",
  "auth/invalid-credential": "Sai email hoặc mật khẩu.",
  "auth/email-already-in-use": "Email đã có tài khoản. Thử đăng nhập hoặc bấm Quên mật khẩu.",
  "auth/weak-password": "Mật khẩu quá yếu.",
  "auth/password-does-not-meet-requirements": "Mật khẩu chưa đủ mạnh.",
  "auth/too-many-requests": "Thử quá nhiều lần. Đợi vài phút.",
  "auth/network-request-failed": "Mất mạng.",
  "auth/expired-action-code": "Link đã hết hạn. Hãy xin link mới.",
  "auth/invalid-action-code": "Link sai hoặc đã dùng. Hãy xin link mới.",
  "auth/operation-not-allowed": "Chủ web chưa bật đăng nhập bằng email.",
  "auth/unauthorized-continue-uri": "Chủ web chưa thêm tên miền này vào Authorized domains.",
};
const doiLoi = (e) => LOI[e && e.code] || "Có lỗi, thử lại sau.";

// Khung hộp thoại chung. Nội dung html là chuỗi cố định, không chèn dữ liệu người dùng.
function hop(html, khiGui) {
  const d = document.createElement("dialog");
  d.className = "hop-mat-khau";
  d.innerHTML = `<form>${html}<p role="status" aria-live="polite"></p>
    <button class="btn btn-plain" type="button" data-dong>Đóng</button></form>`;
  const form = d.querySelector("form");
  const bao = (t) => { d.querySelector("[role=status]").textContent = t; };
  const chay = async (viec) => {
    const nut = [...form.querySelectorAll("button:not([data-dong])")];
    nut.forEach((b) => { b.disabled = true; });
    bao("Đang xử lý…");
    try { await viec(); } catch (e) { bao(doiLoi(e)); }
    nut.forEach((b) => { b.disabled = false; });
  };
  form.addEventListener("submit", (ev) => { ev.preventDefault(); chay(() => khiGui(form, bao, d)); });
  d.querySelector("[data-dong]").onclick = () => d.close();
  d.addEventListener("close", () => d.remove());
  document.body.append(d);
  d.showModal();
  return { d, form, bao, chay };
}

export function moHopEmail({ fb, auth }) {
  const { d, form, bao, chay } = hop(`
    <h2>Đăng nhập bằng email</h2>
    <label>Email <input name="email" type="email" autocomplete="username" required></label>
    <label>Mật khẩu <input name="mk" type="password" autocomplete="current-password" minlength="${TOI_THIEU}" required></label>
    <button class="btn" type="submit">Đăng nhập</button>
    <button class="btn btn-plain" type="button" data-tao>Tạo tài khoản</button>
    <button class="btn btn-plain" type="button" data-quen>Quên mật khẩu?</button>`,
  async (f) => {
    await fb.signInWithEmailAndPassword(auth, f.email.value.trim(), f.mk.value);
    d.close();
  });

  form.querySelector("[data-tao]").onclick = () => {
    if (!form.reportValidity()) return;
    chay(async () => {
      await fb.createUserWithEmailAndPassword(auth, form.email.value.trim(), form.mk.value);
      d.close();
    });
  };

  form.querySelector("[data-quen]").onclick = () => {
    if (!form.email.reportValidity()) return;
    chay(async () => {
      auth.languageCode = "vi";
      try {
        await fb.sendPasswordResetEmail(auth, form.email.value.trim(), { url: location.origin + location.pathname });
      } catch (e) {
        if (e.code !== "auth/user-not-found") throw e;
      }
      // Luôn báo một câu, để người lạ không dò được email nào có tài khoản.
      bao("Nếu email có tài khoản, link đổi mật khẩu đã được gửi. Xem cả mục Spam.");
    });
  };
}

// Gọi một lần khi mở web. Trả về true nếu người dùng đến từ link trong email.
export async function xuLyLinkDatLai({ fb, auth }) {
  const q = new URLSearchParams(location.search);
  const ma = q.get("oobCode");
  if (q.get("mode") !== "resetPassword" || !ma) return false;
  history.replaceState(null, "", location.pathname + location.hash); // không để mã trên thanh địa chỉ

  let email;
  try {
    email = await fb.verifyPasswordResetCode(auth, ma);
  } catch (e) {
    const h = hop("<h2>Không đổi được mật khẩu</h2>", () => {});
    h.bao(doiLoi(e));
    return true;
  }

  const { form } = hop(`
    <h2>Đặt mật khẩu mới</h2>
    <input name="email" type="email" autocomplete="username" readonly aria-label="Tài khoản">
    <label>Mật khẩu mới <input name="mk" type="password" autocomplete="new-password" minlength="${TOI_THIEU}" required></label>
    <label>Nhập lại <input name="mk2" type="password" autocomplete="new-password" required></label>
    <button class="btn" type="submit">Đổi mật khẩu</button>`,
  async (f, bao, d) => {
    if (f.mk.value !== f.mk2.value) return bao("Hai mật khẩu chưa giống nhau.");
    await fb.confirmPasswordReset(auth, ma, f.mk.value);
    await fb.signInWithEmailAndPassword(auth, email, f.mk.value);
    d.close();
  });
  form.email.value = email;
  return true;
}
