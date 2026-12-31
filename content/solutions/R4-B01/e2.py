import math
from collections import Counter, defaultdict
import numpy as np

VAN_BAN = """mỗi ngày tôi học hai giờ vào buổi sáng và một giờ vào buổi tối . buổi sáng tôi làm bài tập giải tích rồi đọc ghi chú vật lý . buổi tối tôi viết mã cho dự án và ghi lại lỗi đã gặp .
khi gặp bài khó tôi viết lại đề bằng lời của mình rồi thử một ví dụ nhỏ . nếu vẫn kẹt tôi hỏi bạn hoặc hỏi trợ lý nhưng luôn kiểm lại kết quả . tôi không chép lời giải vì chép thì không nhớ .
cuối tuần tôi ôn lại sổ lỗi và làm một đề cũ trong thời gian thật . tôi ghi điểm và ghi phần sai để tuần sau học lại . mỗi tháng tôi đọc lại mục tiêu và sửa kế hoạch .
dự án của tôi là một trợ lý học tập nhỏ . nó nhắc lịch học , lưu ghi chú và tìm lại ghi chú cũ . tôi kiểm thử nó bằng hai mươi câu hỏi và sửa khi sai .
tôi học bằng tiếng anh nên tôi ghi thuật ngữ tiếng anh bên cạnh tiếng việt . tôi đọc giáo trình trước khi nghe giảng và ghi câu hỏi để hỏi trên lớp ."""
TU = VAN_BAN.split(); V = sorted(set(TU)); rng = np.random.default_rng(0)


class NGram:
    def __init__(self, n):
        self.n, self.dem, self.ngu_canh = n, defaultdict(Counter), Counter()
        for i in range(len(TU) - n + 1):
            nc, w = tuple(TU[i:i + n - 1]), TU[i + n - 1]; self.dem[nc][w] += 1; self.ngu_canh[nc] += 1

    def xac_suat(self, nc, w, k=0.01):  # làm trơn add-k (k nhỏ vì dữ liệu rất ít)
        return (self.dem[nc][w] + k) / (self.ngu_canh[nc] + k * len(V))

    def ti_le_ngu_canh_la(self, cau):
        tu = cau.split(); nc = [tuple(tu[i - self.n + 1:i]) for i in range(self.n - 1, len(tu))]
        return sum(c not in self.ngu_canh for c in nc) / len(nc)

    def sinh(self, mo_dau, so_tu=20, T=1.0):
        ra = list(mo_dau)
        for _ in range(so_tu):
            nc = tuple(ra[-(self.n - 1):]) if self.n > 1 else (); logp = np.array([math.log(self.xac_suat(nc, w)) for w in V]) / T
            p = np.exp(logp - logp.max()); p /= p.sum(); ra.append(V[rng.choice(len(V), p=p)])
        return " ".join(ra)

    def perplexity(self, cau):
        tu = cau.split(); lp = 0
        for i in range(self.n - 1, len(tu)):
            lp += math.log(self.xac_suat(tuple(tu[i - self.n + 1:i]), tu[i]))
        return math.exp(-lp / max(len(tu) - self.n + 1, 1))


if __name__ == "__main__":
    bi, tri = NGram(2), NGram(3)
    print("bigram T=0.7:", bi.sinh(["buổi", "sáng"], T=0.7)); print("trigram T=0.7:", tri.sinh(["buổi", "sáng"], T=0.7))
    trong = "buổi tối tôi viết mã cho dự án và ghi lại lỗi đã gặp ."; ngoai = "buổi chiều bạn tôi chơi bóng đá ở sân trường rồi về nhà ."
    pb = (bi.perplexity(trong), bi.perplexity(ngoai)); pt = (tri.perplexity(trong), tri.perplexity(ngoai))
    print(f"perplexity bigram trong/ngoài: {pb[0]:.1f}/{pb[1]:.1f}; trigram: {pt[0]:.1f}/{pt[1]:.1f}")
    la_b, la_t = bi.ti_le_ngu_canh_la(ngoai), tri.ti_le_ngu_canh_la(ngoai); print(f"tỉ lệ ngữ cảnh chưa gặp ở câu ngoài: bigram {la_b:.0%}, trigram {la_t:.0%}")
    assert pt[0] < pb[0] and pb[1] > 50 and pt[1] > 50 and la_t > la_b
    print("Giải thích: n-gram chỉ nhớ chuỗi đã thấy, ngữ cảnh ngắn và bùng nổ số tổ hợp; transformer học biểu diễn tổng quát trên ngữ cảnh dài, cần dữ liệu và tham số lớn."); print("OK")
