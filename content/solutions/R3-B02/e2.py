import unicodedata
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline, make_union


def bo_dau(s):
    s = unicodedata.normalize("NFD", s); return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d").lower()


Y_DINH = {
    "so_du": ["số dư tài khoản của tôi", "con bao nhiêu tien", "kiểm tra số dư", "tài khoản còn bao nhiêu", "xem so du", "tiền trong tài khoản", "balance của tôi", "còn bao nhiêu tiền trong thẻ", "so du hien tai", "tôi còn nhiêu tiền"],
    "chuyen_tien": ["chuyển tiền cho mẹ", "chuyen khoan 500k", "gửi tiền sang ngân hàng khác", "chuyển 2 triệu cho An", "tôi muốn chuyển khoản", "chuyen tien nhanh", "chuyển tiền liên ngân hàng", "gửi 1 triệu tới số tài khoản", "chuyển khoản theo số điện thoại", "chuyen cho ban toi"],
    "khoa_the": ["khoá thẻ giúp tôi", "mất thẻ rồi", "khoa the ngay", "thẻ bị đánh cắp", "chặn thẻ tín dụng", "tôi làm rơi thẻ", "khóa thẻ tạm thời", "the bi mat", "dừng thẻ khẩn", "khoá thẻ atm"],
    "sao_ke": ["xem sao kê tháng này", "lịch sử giao dịch", "sao ke 3 thang", "xuất sao kê pdf", "giao dịch gần đây", "lich su chuyen tien", "tải sao kê", "các giao dịch tuần trước", "sao kê thẻ tín dụng", "xem lại giao dịch"],
    "lai_suat": ["lãi suất tiết kiệm bao nhiêu", "lai suat gui 6 thang", "lãi suất vay mua nhà", "gửi tiết kiệm lãi mấy phần trăm", "lãi suất hiện tại", "lai suat the tin dung", "tiết kiệm 12 tháng lãi bao nhiêu", "lãi vay tiêu dùng", "bảng lãi suất", "lãi suất không kỳ hạn"],
    "mo_tai_khoan": ["mở tài khoản mới", "đăng ký tài khoản", "mo the moi", "tôi muốn mở thẻ tín dụng", "mở tài khoản online", "làm thẻ ghi nợ", "dang ky mo tai khoan", "mở sổ tiết kiệm", "mở tài khoản cho con", "thủ tục mở tài khoản"],
    "khieu_nai": ["tôi bị trừ tiền sai", "khiếu nại giao dịch", "giao dich loi nhung van tru tien", "chuyển nhầm tài khoản", "phí gì lạ trong sao kê", "tôi không thực hiện giao dịch này", "khieu nai phi", "tiền chưa về tài khoản người nhận", "giao dịch thất bại nhưng mất tiền", "báo lỗi app"],
    "gap_nhan_vien": ["cho tôi gặp nhân viên", "nói chuyện với người thật", "gap tong dai vien", "kết nối tổng đài", "tôi cần hỗ trợ trực tiếp", "chat với nhân viên", "gọi cho tôi", "toi muon gap nguoi", "hỗ trợ viên ơi", "chuyển máy cho nhân viên"],
}
X = [c for cs in Y_DINH.values() for c in cs]; y = [k for k, cs in Y_DINH.items() for _ in cs]
MO_HINH = make_pipeline(make_union(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), preprocessor=bo_dau), TfidfVectorizer(analyzer="word", ngram_range=(1, 2), preprocessor=bo_dau)), LogisticRegression(max_iter=3000, C=20))


def du_doan(mo_hinh, cau, nguong=0.5):
    p = mo_hinh.predict_proba([cau])[0]; i = int(np.argmax(p))
    return (mo_hinh.classes_[i], float(p[i])) if p[i] >= nguong else ("gap_nhan_vien", float(p[i]))


if __name__ == "__main__":
    diem = cross_val_score(MO_HINH, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0)); print(f"độ chính xác kiểm định chéo {diem.mean():.2f} ± {diem.std():.2f} (80 câu mẫu; muốn cao hơn phải thu thêm câu thật)")
    MO_HINH.fit(X, y)
    for cau in ["con bao nhieu tien trong tk", "khoa gium cai the", "thời tiết hôm nay thế nào"]:
        print(cau, "->", du_doan(MO_HINH, cau))
    assert diem.mean() >= 0.78 and du_doan(MO_HINH, "thời tiết hôm nay thế nào")[0] == "gap_nhan_vien" and du_doan(MO_HINH, "khoa gium cai the")[0] == "khoa_the"
    print("OK")
