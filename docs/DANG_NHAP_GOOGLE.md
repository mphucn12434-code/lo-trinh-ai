# Bật đăng nhập Google và lưu lộ trình lên tài khoản

Site dùng Firebase Authentication (đăng nhập Google) và Cloud Firestore (lưu tiến độ) ở gói miễn phí Spark. Bạn cần tự tạo project vì việc này gắn với tài khoản Google của bạn. Mất khoảng 10 phút.

Trạng thái ngày 21/12/2026: mã đăng nhập và đồng bộ đã viết xong và chạy đúng với Firebase giả lập (`tools/test_cloud_mock.py`). **Chưa chạy với Firebase thật.** Tên các mục trong Firebase Console dưới đây theo trí nhớ về giao diện Console, có thể đã đổi; nếu khác, tìm mục có tên gần nhất.

## Các bước

1. Mở https://console.firebase.google.com, tạo một project mới. Không cần bật Google Analytics.
2. Vào **Authentication**, mở tab phương thức đăng nhập, bật nhà cung cấp **Google**, chọn email hỗ trợ, lưu.
3. Vào **Firestore Database**, tạo database ở chế độ production, chọn vùng gần Việt Nam.
4. Trong Firestore, mở tab **Rules**, thay toàn bộ bằng đoạn dưới rồi xuất bản:

   ```
   rules_version = '2';
   service cloud.firestore {
     match /databases/{database}/documents {
       match /progress/{uid} {
         allow read, write: if request.auth != null && request.auth.uid == uid;
       }
       match /answers/{uid} {
         allow read, write: if request.auth != null && request.auth.uid == uid;
       }
     }
   }
   ```

   Quy tắc này chỉ cho mỗi tài khoản đọc và ghi hai tài liệu của chính nó: `progress` (tiến độ, điểm) và `answers` (bài làm).
5. Ở trang tổng quan project, thêm một **ứng dụng web**. Firebase hiện đoạn `firebaseConfig`.
6. Mở `site/config.js`, thay dòng `export const firebaseConfig = null;` bằng:

   ```js
   export const firebaseConfig = {
     apiKey: "...",
     authDomain: "<project-id>.firebaseapp.com",
     projectId: "<project-id>",
     appId: "..."
   };
   ```

   Các giá trị này là định danh công khai của project, không phải mật khẩu. Thứ bảo vệ dữ liệu là Rules ở bước 4.
7. Chạy site (`python -m http.server 8765` ở thư mục gốc dự án), mở `http://localhost:8765/site/`, bấm **Đăng nhập bằng Google**.

## Điều cần biết

- `localhost` nằm sẵn trong danh sách tên miền được phép của Firebase Authentication. Khi đưa site lên một tên miền, thêm tên miền đó ở Authentication, phần cài đặt, mục tên miền được uỷ quyền.
- Máy tính bảng không mở được `localhost` của PC. Muốn đăng nhập trên máy tính bảng thì site phải nằm ở một địa chỉ HTTPS; việc triển khai chưa làm vì bạn chưa yêu cầu.
- Dữ liệu lưu: một tài liệu `progress/<uid>` chứa các bài, bài tập đã đánh dấu, nhánh đã chọn, điểm kiểm tra và bài xem gần nhất. Không lưu gì khác.
- Khi đăng nhập, bản trên máy và bản trên tài khoản được gộp: với từng mục, lần sửa sau cùng thắng.
- Phiên bản SDK nạp từ CDN là 13.1.0, lấy theo trang "Alternative ways to add Firebase to your JavaScript project" của Firebase xem ngày 21/12/2026. Đổi phiên bản ở hằng `SDK` trong `site/js/cloud.js`.
- Không muốn dùng Firebase: để `firebaseConfig = null`. Trang Tiến độ có nút tải và nạp bản sao lưu để chuyển tiến độ giữa các máy bằng file.

## Cách nhanh hơn (từ 21/12/2026)

Không cần sửa file `site/config.js`: bấm nút **Đăng nhập** trên thanh trên, làm theo các bước trong hộp thoại, dán đoạn `firebaseConfig` copy từ Firebase console rồi bấm **Lưu cấu hình**. Cấu hình được lưu trong trình duyệt; mỗi máy (PC, máy tính bảng) dán một lần. Đăng nhập chỉ chạy khi trang mở qua địa chỉ web (https://... hoặc http://localhost), không chạy khi mở thẳng file HTML từ ổ đĩa. Nhớ thêm địa chỉ của trang (ví dụ `<tên-tài-khoản>.github.io`) vào Authentication, Settings, Authorized domains.

## Đưa website lên GitHub Pages (bền, miễn phí)

Cách chính (tự động): đẩy cả repo dự án lên GitHub. Workflow `.github/workflows/pages.yml` chạy `tools/validate.py`, build `dist/index.html` bằng `tools/build_single.py --out dist/index.html` rồi triển khai thư mục `dist` sau mỗi lần push vào `main`.

1. Tạo repo công khai trên GitHub, push nhánh `main` của dự án.
2. Settings, Pages, Build and deployment: Source là GitHub Actions (làm một lần).
3. Xem tab Actions; khi job `deploy` xong, trang có ở `https://<tên-tài-khoản>.github.io/<tên-repo>/`.
4. Trước khi push: `tools/scan_secrets.sh <đường dẫn gitleaks>` quét khoá bí mật trong cả lịch sử git và `dist/`. `firebaseConfig` là định danh công khai, được phép có.

Cách tay (không cần Actions): tạo repo, Upload files một file `index.html` lấy từ `python3 tools/build_single.py --out dist/index.html`, rồi chọn Source là Deploy from a branch, `main`, `/ (root)`.

Đăng nhập trên GitHub Pages: thêm `<tên-tài-khoản>.github.io` vào Authentication, Settings, Authorized domains của Firebase. Ghi `firebaseConfig` vào `site/config.js` thì bản build nhúng sẵn, người học bấm Đăng nhập Google là vào thẳng. Nút phụ Dùng email (đăng nhập, tạo tài khoản, quên mật khẩu) cần bật thêm Email/Password ở Sign-in method; email đặt lại mật khẩu dẫn về đúng trang đang mở.
