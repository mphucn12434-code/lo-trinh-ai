// Cấu hình đăng nhập Google và đồng bộ tiến độ (Firebase, gói miễn phí).
// Để trống (null) thì site vẫn chạy đầy đủ và lưu tiến độ trên trình duyệt.
// Cách lấy cấu hình: xem docs/DANG_NHAP_GOOGLE.md. Các giá trị này là định danh công khai
// của project Firebase, không phải mật khẩu; quyền truy cập dữ liệu do Firestore Rules quyết định.
//
// export const firebaseConfig = {
//   apiKey: "...",
//   authDomain: "<project-id>.firebaseapp.com",
//   projectId: "<project-id>",
//   appId: "..."
// };
export const firebaseConfig = {
  apiKey: "AIzaSyBHZBs9A1Ex8ajflMQPVjZHkZoiIv5eSjU",
  authDomain: "lo-trinh-hackathon.firebaseapp.com",
  projectId: "lo-trinh-hackathon",
  storageBucket: "lo-trinh-hackathon.firebasestorage.app",
  messagingSenderId: "1079795875830",
  appId: "1:1079795875830:web:241ed7c270e67227f551d7"
};
