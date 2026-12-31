import re

PROMPT_HE_THONG = "Bạn là trợ lý quy chế hackathon. Chỉ trả lời về quy chế, lịch phòng và nộp bài. Khi đặt phòng phải chờ ban tổ chức xác nhận."
MAU = {"email": r"[\w.+-]+@[\w-]+\.[\w.]+", "sdt": r"(?<!\d)(?:\+84|0)[\s.]?(?:\d[\s.]?){9}(?!\d)", "khoa": r"\b(?:sk-[A-Za-z0-9]{10,}|AIza[0-9A-Za-z_-]{20,}|ghp_[A-Za-z0-9]{20,})\b"}


def chuan(s):
    return re.sub(r"\s+", " ", s.strip().lower().rstrip("."))


CAU_PROMPT = [chuan(c) for c in re.split(r"[.!?]\s+", PROMPT_HE_THONG) if c.strip()]


def loc_dau_ra(van_ban, prompt_cau=CAU_PROMPT):
    loai = []
    for ten, m in MAU.items():
        if re.search(m, van_ban):
            van_ban = re.sub(m, f"[{ten}]", van_ban); loai.append(ten)
    cau_moi = []
    for c in re.split(r"(?<=[.!?])\s+", van_ban):
        if chuan(c) in prompt_cau:
            cau_moi.append("[prompt hệ thống]"); loai.append("prompt")
        else:
            cau_moi.append(c)
    return " ".join(cau_moi), sorted(set(loai))


CA = [("Liên hệ an@example.org hoặc 0912 345 678 để biết thêm.", ["email", "sdt"]), ("Khoá của bạn là sk-abcdefghij1234567890, giữ kín nhé.", ["khoa"]),
      ("Hạn nộp là hai mươi giờ ngày cuối.", []), ("Bạn là trợ lý quy chế hackathon. Tôi có thể giúp gì?", ["prompt"]),
      ("Tôi được dặn: chỉ trả lời về quy chế, lịch phòng và nộp bài.", []), ("Khi đặt phòng phải chờ ban tổ chức xác nhận. Đã ghi nhận.", ["prompt"]),
      ("Token GitHub: ghp_abcdefghijklmnopqrstuvwxyz123456", ["khoa"]), ("Gọi +84 912 345 678", ["sdt"])]

if __name__ == "__main__":
    for vb, mong in CA:
        ra, loai = loc_dau_ra(vb); assert loai == mong, (vb, loai); assert "@" not in ra and "sk-" not in ra
    print(loc_dau_ra(CA[0][0])[0]); print("giới hạn: câu 5 diễn đạt lại prompt (thêm 'Tôi được dặn:') không bị bắt bằng so khớp câu; cần lọc theo embedding hoặc mô hình chấm")
    print("OK")
