"""Thử luồng đăng nhập và đồng bộ của site với Firebase GIẢ LẬP.

Script chặn các yêu cầu tới SDK Firebase và site/config.js rồi trả về module giả chạy trong
trình duyệt. Nó kiểm tra phần mã nối của site (đăng nhập, kéo về, gộp, đẩy lên, đăng xuất),
KHÔNG kiểm tra dịch vụ Firebase thật hay màn hình đăng nhập của Google.

Cần: pip install playwright; playwright install chromium; máy chủ tĩnh chạy ở gốc dự án:
    python3 -m http.server 8765 --bind 127.0.0.1
Dùng: python3 tools/test_cloud_mock.py
"""
import json
import sys

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/site/"
CONFIG = 'export const firebaseConfig = { apiKey: "test", authDomain: "test.firebaseapp.com", projectId: "test", appId: "test" };'
APP = "export function initializeApp(cfg) { return { cfg }; }"
AUTH = """
const listeners = []; let user = null;
export function getAuth() { return { useDeviceLanguage() {} }; }
export class GoogleAuthProvider {}
export async function getRedirectResult() { return null; }
export function onAuthStateChanged(auth, cb) { listeners.push(cb); setTimeout(() => cb(user), 0); }
export async function signInWithPopup() { user = { uid: "u1", displayName: "Người thử", email: "thu@example.com" }; listeners.forEach((cb) => cb(user)); }
export async function signInWithRedirect() {}
export async function signOut() { user = null; listeners.forEach((cb) => cb(null)); }
// Email và mật khẩu: tài khoản giả lưu trong bộ nhớ trang, không ghi ra đâu cả.
const accounts = { "an@example.com": "matkhau-cu-123" };
const err = (code) => Object.assign(new Error(code), { code });
const signInAs = (email) => { user = { uid: "e:" + email, displayName: null, email }; listeners.forEach((cb) => cb(user)); };
window.__resetMails = [];
export async function signInWithEmailAndPassword(auth, email, pw) { if (accounts[email] !== pw) throw err("auth/invalid-credential"); signInAs(email); }
export async function createUserWithEmailAndPassword(auth, email, pw) { if (email in accounts) throw err("auth/email-already-in-use"); accounts[email] = pw; signInAs(email); }
export async function sendPasswordResetEmail(auth, email, settings) { if (!(email in accounts)) throw err("auth/user-not-found"); window.__resetMails.push({ email, url: settings.url, lang: auth.languageCode }); }
export async function verifyPasswordResetCode(auth, code) { if (code !== "MA-THU") throw err("auth/invalid-action-code"); return "an@example.com"; }
export async function confirmPasswordReset(auth, code, pw) { if (code !== "MA-THU") throw err("auth/invalid-action-code"); accounts["an@example.com"] = pw; }
"""
STORE = """
export function getFirestore() { return {}; }
export function doc(db, col, id) { return { key: col + "/" + id }; }
export async function getDoc(ref) { const raw = localStorage.getItem("mock:" + ref.key); return { exists: () => raw !== null, data: () => JSON.parse(raw) }; }
export async function setDoc(ref, data) { localStorage.setItem("mock:" + ref.key, JSON.stringify(data)); window.__pushes = (window.__pushes || 0) + 1; }
export function serverTimestamp() { return Date.now(); }
"""


NO_CONFIG = "export const firebaseConfig = null;"


def js(body):
    return {"status": 200, "content_type": "text/javascript", "body": body}


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route("**/site/config.js", lambda r: r.fulfill(**js(CONFIG)))
        page.route("**/firebasejs/**/firebase-app.js", lambda r: r.fulfill(**js(APP)))
        page.route("**/firebasejs/**/firebase-auth.js", lambda r: r.fulfill(**js(AUTH)))
        page.route("**/firebasejs/**/firebase-firestore.js", lambda r: r.fulfill(**js(STORE)))

        page.goto(BASE)
        page.wait_for_selector(".route li")
        # Bản trên "tài khoản": B02 đã học; B01 bị bỏ đánh dấu ở một thời điểm rất muộn.
        remote = {"v": 1, "lessons": {"K1-B02": [1, 5], "K1-B01": [0, 9e15]}, "exercises": {}, "branches": {"R4": [1, 5]}, "quizzes": {}, "last": None}
        page.evaluate("(r) => localStorage.setItem('mock:progress/u1', JSON.stringify({ json: JSON.stringify(r) }))", remote)
        # Bản trên máy: B01 và B03 đã học.
        for lesson in ("K1-B01", "K1-B03"):
            page.goto(BASE + f"#/bai/{lesson}")
            page.get_by_role("button", name="Học xong").click()

        page.get_by_role("button", name="Đăng nhập Google").click()
        page.wait_for_function("document.getElementById('account').textContent.includes('đã đồng bộ')")
        local = json.loads(page.evaluate("localStorage.getItem('lo-trinh-ai.tien-do.v1')"))
        cloud = json.loads(json.loads(page.evaluate("localStorage.getItem('mock:progress/u1')"))["json"])
        assert local["lessons"]["K1-B02"][0] == 1, "bài chỉ có trên tài khoản phải được kéo về"
        assert local["lessons"]["K1-B03"][0] == 1, "bài chỉ có trên máy phải được giữ"
        assert local["lessons"]["K1-B01"][0] == 0, "lần sửa muộn hơn (bỏ đánh dấu) phải thắng"
        assert local["branches"]["R4"][0] == 1, "nhánh đã chọn trên tài khoản phải được kéo về"
        assert cloud["lessons"] == local["lessons"], "sau khi gộp, bản trên tài khoản phải bằng bản trên máy"

        # Thay đổi sau khi đăng nhập được đẩy lên sau khoảng trễ ngắn.
        pushes = page.evaluate("window.__pushes")
        page.goto(BASE + "#/bai/K1-B04")
        page.get_by_role("button", name="Học xong").click()
        page.wait_for_function(f"window.__pushes > {pushes}", timeout=10000)
        cloud = json.loads(json.loads(page.evaluate("localStorage.getItem('mock:progress/u1')"))["json"])
        assert cloud["lessons"]["K1-B04"][0] == 1, "thay đổi mới phải lên tài khoản"

        page.get_by_role("button", name="Đăng xuất").click()
        page.wait_for_selector("#account button:has-text('Đăng nhập Google')")
        page.goto(BASE + "#/tien-do")
        page.wait_for_selector(".notice")
        assert "Tiến độ chỉ lưu trên trình duyệt này" in page.inner_text(".notice")
        assert not errors, errors
        browser.close()
    print("OK: đăng nhập, kéo về, gộp, đẩy lên, đăng xuất chạy đúng với Firebase giả lập")
    test_login_button()
    print("OK: nút Đăng nhập mở hộp thoại, dán cấu hình rồi đăng nhập được (Firebase giả lập)")
    test_no_email_login()
    print("OK: chỉ còn đăng nhập Google, không có nút Dùng email hay ô mật khẩu")
    return 0


PASTE = """// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: 'AIzaSyThu',
  authDomain: "thu-lo-trinh.firebaseapp.com",
  projectId: "thu-lo-trinh",
  storageBucket: "thu-lo-trinh.firebasestorage.app",
  appId: "1:123:web:abc",
};"""


def test_login_button():
    """Không có site/config.js: nút Đăng nhập phải mở hộp thoại (không chuyển sang trang Tiến độ),
    nhận cấu hình dán vào, rồi đăng nhập được."""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route("**/site/config.js", lambda r: r.fulfill(**js(NO_CONFIG)))
        page.route("**/firebasejs/**/firebase-app.js", lambda r: r.fulfill(**js(APP)))
        page.route("**/firebasejs/**/firebase-auth.js", lambda r: r.fulfill(**js(AUTH)))
        page.route("**/firebasejs/**/firebase-firestore.js", lambda r: r.fulfill(**js(STORE)))
        page.goto(BASE)
        page.wait_for_selector(".route li")
        page.evaluate("localStorage.clear()")
        page.reload()
        page.wait_for_selector(".route li")

        page.locator("#account").get_by_role("button", name="Đăng nhập").click()
        dlg = page.locator("dialog#login-dialog[open]")
        dlg.wait_for()
        assert page.evaluate("location.hash") in ("", "#/"), "nút Đăng nhập không được chuyển trang"
        assert "Firebase console" in dlg.inner_text()

        page.fill("#firebase-config", "abc")                      # dán sai
        dlg.get_by_role("button", name="Lưu cấu hình").click()
        assert dlg.locator(".dialog-error").inner_text().strip(), "dán sai phải báo lỗi"
        page.fill("#firebase-config", PASTE)                       # dán đúng đoạn copy từ Firebase console
        with page.expect_navigation():
            dlg.get_by_role("button", name="Lưu cấu hình").click()
        saved = json.loads(page.evaluate("localStorage.getItem('lo-trinh-ai.firebase-config')"))
        assert saved["projectId"] == "thu-lo-trinh" and saved["apiKey"] == "AIzaSyThu"

        page.locator("#account").get_by_role("button", name="Đăng nhập Google").click()
        page.wait_for_function("document.getElementById('account').textContent.includes('Người thử')")
        page.get_by_role("button", name="Đăng xuất").click()
        page.wait_for_selector("#account button:has-text('Đăng nhập Google')")

        page.goto(BASE + "#/tien-do")                              # nút trên trang Tiến độ khi chưa có cấu hình
        page.evaluate("localStorage.removeItem('lo-trinh-ai.firebase-config')")
        page.reload()
        page.locator("main .notice").get_by_role("button", name="Đăng nhập", exact=True).click()
        page.locator("dialog#login-dialog[open]").wait_for()
        page.keyboard.press("Escape")
        assert page.locator("dialog#login-dialog").count() == 0
        assert not errors, errors
        browser.close()



def test_no_email_login():
    """Chỉ còn đăng nhập Google: không có nút Dùng email, không có hộp mật khẩu, link đặt lại mật khẩu không mở gì."""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route("**/site/config.js", lambda r: r.fulfill(**js(CONFIG)))
        page.route("**/firebasejs/**/firebase-app.js", lambda r: r.fulfill(**js(APP)))
        page.route("**/firebasejs/**/firebase-auth.js", lambda r: r.fulfill(**js(AUTH)))
        page.route("**/firebasejs/**/firebase-firestore.js", lambda r: r.fulfill(**js(STORE)))
        page.goto(BASE + "?mode=resetPassword&oobCode=MA-THU#/tien-do")
        page.wait_for_selector("#account button:has-text('Đăng nhập Google')")
        page.wait_for_selector("main .notice button:has-text('Đăng nhập Google')")
        assert page.get_by_role("button", name="Dùng email").count() == 0, "không còn nút Dùng email"
        assert page.locator("input[type=password], dialog.hop-mat-khau").count() == 0, "không còn ô mật khẩu"
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    sys.exit(main())
