import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

TICH_CUC = ["app chạy mượt và đẹp", "đội hỗ trợ rất nhiệt tình", "demo ấn tượng, ý tưởng hay", "giao diện dễ dùng", "mình rất thích tính năng này",
            "phản hồi nhanh, đúng ý", "tài liệu rõ ràng dễ hiểu", "kết quả chính xác và nhanh", "trải nghiệm tuyệt vời", "đáng để thử ngay",
            "làm việc nhóm hiệu quả", "bot trả lời rất đúng", "thiết kế gọn và sáng", "cài đặt đơn giản", "rất hài lòng với sản phẩm",
            "ý tưởng sáng tạo và hữu ích", "mentor góp ý rất hay", "chạy ổn định suốt buổi", "tốc độ tải nhanh", "mình sẽ giới thiệu cho bạn bè"]
TIEU_CUC = ["app hay bị treo", "đăng nhập lỗi liên tục", "giao diện rối và khó dùng", "bot trả lời sai nhiều", "tải trang rất chậm",
            "tài liệu thiếu và khó hiểu", "demo bị crash giữa chừng", "kết quả không chính xác", "trải nghiệm tệ", "không đáng thời gian",
            "nhóm phối hợp kém", "tính năng này vô dụng", "thiết kế xấu và tối", "cài đặt phức tạp quá", "rất thất vọng với sản phẩm",
            "ý tưởng cũ và nhàm chán", "không ai hỗ trợ khi lỗi", "mất dữ liệu sau khi lưu", "nút bấm không phản hồi", "mình sẽ gỡ app này"]


class PipelineNho:
    def __init__(self, cau, nhan):
        self.vec = CountVectorizer(); X = self.vec.fit_transform(cau); self.clf = LogisticRegression(max_iter=1000).fit(X, nhan)

    def tien_xu_ly(self, cau):
        return self.vec.transform(cau)

    def mo_hinh(self, X):
        return self.clf.predict_proba(X)

    def hau_xu_ly(self, P):
        return [{"label": "POSITIVE" if p[1] >= 0.5 else "NEGATIVE", "score": float(max(p))} for p in P]

    def __call__(self, dau_vao):
        cau = [dau_vao] if isinstance(dau_vao, str) else list(dau_vao)
        return self.hau_xu_ly(self.mo_hinh(self.tien_xu_ly(cau)))


if __name__ == "__main__":
    tr = TICH_CUC[:15] + TIEU_CUC[:15]; ytr = [1] * 15 + [0] * 15
    te = TICH_CUC[15:] + TIEU_CUC[15:]; yte = [1] * 5 + [0] * 5
    pipe = PipelineNho(tr, ytr)
    mot = pipe("app chạy ổn định và nhanh"); assert isinstance(mot, list) and set(mot[0]) == {"label", "score"} and 0 <= mot[0]["score"] <= 1
    kq = pipe(te); acc = np.mean([(r["label"] == "POSITIVE") == bool(y) for r, y in zip(kq, yte)])
    print("độ chính xác", acc, "| ví dụ:", mot)
    assert acc >= 0.8
    print("OK")
