from common import lesson, ex, fr
from lessons_a import lec, FILES, PSETS, PSET_NOTE

LESSONS = [
lesson("K3", 6, "Mô phỏng Monte Carlo và luật số lớn", 4,
    "Ước lượng được một đại lượng bằng mô phỏng Monte Carlo và giải thích vì sao nhiều lần thử hơn cho kết quả ổn định hơn.",
    ["Tính kỳ vọng của một trò chơi có thưởng",
     "Phát biểu luật số lớn và chỉ ra gambler's fallacy",
     "Tính phương sai và độ lệch chuẩn của một mẫu",
     "Mô tả sai số của ước lượng giảm theo căn số lần thử",
     "Ước lượng một xác suất hoặc một diện tích bằng Monte Carlo"],
    lec(6, "lecture-6-monte-carlo-simulation", "Monte Carlo Simulation",
        "Toàn bộ video Lecture 6; đọc slide Lecture 6 và chạy Code File for Lecture 6 (PY).", "OgO1gpXSUzU"),
    [fr("Python Docs: statistics", "https://docs.python.org/3/library/statistics.html",
        "Các mục Averages and measures of central location và Measures of spread",
        "Các hàm mean, median, pstdev, stdev có sẵn và khác biệt giữa độ lệch chuẩn của tổng thể với của mẫu.")],
    [("Lecture Slides and Files", FILES, "Dòng SES 6: slide và Code File for Lecture 6; chạy lại mô phỏng trong file với số lần thử tăng dần"),
     ("Problem Set 3: Robot Simulation", PSETS, "Phần chạy nhiều lần thử và lấy trung bình. " + PSET_NOTE)],
    [
    ex("nhan_biet", "tinh_toan",
       "Bàn roulette kiểu châu Âu có 37 ô (0 tới 36), kiểu Mỹ có 38 ô (thêm ô 00). Đặt 1 đồng vào một số: trúng được trả 35 đồng tiền thắng và giữ lại tiền cược, trượt mất 1 đồng. (a) Tính kỳ vọng tiền thắng mỗi ván ở từng loại bàn. (b) Sau 10 000 ván, kỳ vọng tổng tiền thắng là bao nhiêu? (c) Vừa trượt 30 ván liên tiếp, xác suất trúng ván kế tiếp là bao nhiêu?",
       "Kỳ vọng = xác suất trúng × tiền thắng + xác suất trượt × tiền thua. Các ván độc lập với nhau.",
       "Bước 1: châu Âu: (1/37) × 35 + (36/37) × (−1) = −1/37, khoảng −0,0270 đồng mỗi ván. Bước 2: Mỹ: (1/38) × 35 + (37/38) × (−1) = −2/38 = −1/19, khoảng −0,0526 đồng mỗi ván. Bước 3: sau 10 000 ván: khoảng −270 đồng và −526 đồng. Bước 4: xác suất trúng ván kế tiếp vẫn là 1/37 (hoặc 1/38); bàn quay không nhớ các ván trước. Tin rằng sắp đến lượt trúng là gambler's fallacy. File lời giải tính bằng phân số và mô phỏng 2 triệu ván để đối chiếu kỳ vọng.",
       "Hai kỳ vọng đúng dạng phân số và thập phân (5 điểm). Tổng sau 10 000 ván đúng (2 điểm). Trả lời đúng câu c và gọi đúng tên sai lầm (3 điểm).",
       r'''import random
from fractions import Fraction


def ky_vong(so_o):
    return Fraction(1, so_o) * 35 + Fraction(so_o - 1, so_o) * (-1)


def mo_phong(so_o, so_van, rng):
    tong = 0
    for _ in range(so_van):
        tong += 35 if rng.randrange(so_o) == 7 else -1     # đặt vào ô số 7
    return tong / so_van


if __name__ == "__main__":
    au, my = ky_vong(37), ky_vong(38)
    print(au, float(au), my, float(my))
    assert au == Fraction(-1, 37) and my == Fraction(-1, 19)
    assert round(float(au) * 10_000) == -270 and round(float(my) * 10_000) == -526
    rng = random.Random(6)
    tb = mo_phong(37, 2_000_000, rng)
    print(f"mô phỏng 2 triệu ván kiểu châu Âu: {tb:.4f} đồng mỗi ván")
    assert abs(tb - float(au)) < 0.02          # độ lệch chuẩn của trung bình khoảng 0,004
    print("OK")
'''),
    ex("van_dung", "code",
       "Kiểm chứng luật số lớn và quy luật căn n bằng mô phỏng tung đồng xu cân đối. Viết hàm ti_le_ngua(n, rng) trả về tỉ lệ mặt ngửa trong n lần tung. Với n = 100 và n = 10 000, lặp 300 lần thí nghiệm mỗi mức rồi tính độ lệch chuẩn của 300 tỉ lệ thu được. So hai độ lệch chuẩn với giá trị lý thuyết 0,5/căn n và với nhau.",
       "Dùng statistics.pstdev cho 300 giá trị. Tăng n lên 100 lần thì độ lệch chuẩn của tỉ lệ giảm 10 lần.",
       "Bước 1: ti_le_ngua đếm số lần rng.random() < 0,5 rồi chia n. Bước 2: lý thuyết: độ lệch chuẩn của tỉ lệ là căn của 0,25/n: 0,05 với n = 100 và 0,005 với n = 10 000. Bước 3: mô phỏng 300 thí nghiệm mỗi mức; hai độ lệch chuẩn thực nghiệm lệch lý thuyết không quá 15%. Bước 4: tỉ số giữa hai độ lệch chuẩn gần 10. Bước 5: diễn giải: luật số lớn nói tỉ lệ tiến về 0,5 khi n tăng; quy luật căn n nói tốc độ tiến: muốn thêm một chữ số chính xác phải tăng số lần thử 100 lần.",
       "Hai độ lệch chuẩn thực nghiệm khớp lý thuyết trong 15% (5 điểm). Tỉ số nằm trong khoảng 8 tới 12 (3 điểm). Diễn giải đúng ý nghĩa của căn n (2 điểm).",
       r'''import random
import statistics


def ti_le_ngua(n, rng):
    return sum(1 for _ in range(n) if rng.random() < 0.5) / n


if __name__ == "__main__":
    rng = random.Random(100)
    do_lech = {}
    for n in (100, 10_000):
        ti_le = [ti_le_ngua(n, rng) for _ in range(300)]
        do_lech[n] = statistics.pstdev(ti_le)
        ly_thuyet = 0.5 / n ** 0.5
        print(f"n = {n:>6}: trung bình {statistics.mean(ti_le):.4f}, độ lệch chuẩn {do_lech[n]:.4f} (lý thuyết {ly_thuyet:.4f})")
        assert abs(statistics.mean(ti_le) - 0.5) < 0.01
        assert abs(do_lech[n] - ly_thuyet) / ly_thuyet < 0.15
    ti_so = do_lech[100] / do_lech[10_000]
    print(f"tỉ số hai độ lệch chuẩn: {ti_so:.1f}")
    assert 8 < ti_so < 12
    print("OK")
'''),
    ex("mo_rong", "code",
       "Ước lượng số π bằng Monte Carlo: gieo điểm ngẫu nhiên đều trong hình vuông cạnh 2 tâm gốc toạ độ, đếm tỉ lệ điểm rơi vào hình tròn bán kính 1. (a) Viết hàm uoc_luong_pi(n, rng). (b) Với n = 1 000, 10 000, 100 000, tính sai số so với math.pi. (c) Từ độ lệch chuẩn lý thuyết của ước lượng, cần n cỡ bao nhiêu để sai số chuẩn dưới 0,001?",
       "Tỉ lệ điểm trong hình tròn xấp xỉ diện tích hình tròn chia diện tích hình vuông, tức π/4. Ước lượng là 4 lần một tỉ lệ có p = π/4.",
       "Bước 1: sinh x, y đều trong [−1, 1]; điểm nằm trong hình tròn khi x² + y² ≤ 1; trả về 4 × tỉ lệ. Bước 2: sai số chuẩn của ước lượng là 4 × căn của p(1 − p)/n với p = π/4, tức khoảng 1,642/căn n: 0,052 với n = 1 000; 0,016 với n = 10 000; 0,0052 với n = 100 000. Bước 3: ba sai số thực tế phải nhỏ hơn 4 lần sai số chuẩn tương ứng. Bước 4: muốn sai số chuẩn dưới 0,001 cần căn n > 1 642, tức n khoảng 2,7 triệu điểm. Kết luận: Monte Carlo dễ viết và áp dụng được cho hình bất kỳ, nhưng hội tụ chậm.",
       "Hàm đúng (3 điểm). Ba sai số nằm trong 4 lần sai số chuẩn (3 điểm). Công thức sai số chuẩn và ước lượng n khoảng 2,7 triệu (4 điểm).",
       r'''import math
import random


def uoc_luong_pi(n, rng):
    trong = 0
    for _ in range(n):
        x = rng.uniform(-1, 1)
        y = rng.uniform(-1, 1)
        if x * x + y * y <= 1:
            trong += 1
    return 4 * trong / n


if __name__ == "__main__":
    rng = random.Random(314)
    p = math.pi / 4
    for n in (1_000, 10_000, 100_000):
        se = 4 * math.sqrt(p * (1 - p) / n)
        uoc_luong = uoc_luong_pi(n, rng)
        print(f"n = {n:>7}: {uoc_luong:.4f}, sai số {abs(uoc_luong - math.pi):.4f}, sai số chuẩn {se:.4f}")
        assert abs(uoc_luong - math.pi) < 4 * se
    he_so = 4 * math.sqrt(p * (1 - p))
    n_can = (he_so / 0.001) ** 2
    print(f"hệ số {he_so:.3f}; cần khoảng {n_can:,.0f} điểm")
    assert abs(he_so - 1.642) < 0.001 and 2_600_000 < n_can < 2_800_000
    print("OK")
'''),
    ],
    ["Kỳ vọng âm 2,7% mỗi ván nghĩa là gì với người chơi 100 ván, và với nhà cái sau 1 triệu ván?",
     "Luật số lớn có nói rằng sau chuỗi thua thì sắp đến lượt thắng không?",
     "Vì sao muốn sai số giảm một nửa phải tăng số lần thử lên bốn lần?"]),

lesson("K3", 7, "Phân phối chuẩn, định lý giới hạn trung tâm và khoảng tin cậy", 4,
    "Lập được khoảng tin cậy 95% cho một giá trị trung bình và giải thích nó dựa trên định lý giới hạn trung tâm.",
    ["Mô tả phân phối chuẩn bằng trung bình và độ lệch chuẩn",
     "Áp dụng quy tắc 68, 95, 99,7",
     "Phát biểu định lý giới hạn trung tâm cho trung bình mẫu",
     "Tính khoảng tin cậy 95% bằng trung bình cộng trừ 1,96 sai số chuẩn",
     "Diễn giải đúng ý nghĩa của mức tin cậy 95%"],
    lec(7, "lecture-7-confidence-intervals", "Confidence Intervals",
        "Toàn bộ video Lecture 7; đọc slide Lecture 7 và chạy Code File for Lecture 7 (PY).", "rUxP7TM8-wo"),
    [fr("Python Docs: statistics", "https://docs.python.org/3/library/statistics.html",
        "Mục NormalDist objects",
        "Lớp NormalDist tính cdf, inv_cdf và xác suất trong một khoảng mà không cần cài thêm thư viện.")],
    [("Lecture Slides and Files", FILES, "Dòng SES 7: slide và Code File for Lecture 7"),
     ("Problem Set 4: Simulating the Spread of Disease and Bacteria Population", PSETS, "Phần tính khoảng tin cậy từ nhiều lần mô phỏng. " + PSET_NOTE)],
    [
    ex("nhan_biet", "tinh_toan",
       "Điểm một bài thi có phân phối chuẩn với trung bình 6,5 và độ lệch chuẩn 1,2. Dùng quy tắc 68, 95, 99,7: (a) khoảng nào chứa khoảng 68% số điểm? (b) khoảng nào chứa khoảng 95%? (c) khoảng bao nhiêu phần trăm thí sinh trên 8,9 điểm? Sau đó tính lại ba câu bằng statistics.NormalDist để thấy quy tắc gần đúng tới mức nào.",
       "68% nằm trong 1 độ lệch chuẩn quanh trung bình, 95% trong khoảng 2 độ lệch chuẩn. Phân phối chuẩn đối xứng nên phần ngoài chia đều hai phía.",
       "Bước 1: 68%: từ 6,5 − 1,2 tới 6,5 + 1,2, tức 5,3 tới 7,7. Bước 2: 95%: từ 6,5 − 2,4 tới 6,5 + 2,4, tức 4,1 tới 8,9. Bước 3: ngoài khoảng 2 độ lệch chuẩn còn khoảng 5%, chia đôi: khoảng 2,5% trên 8,9. Bước 4: tính chính xác bằng NormalDist(6.5, 1.2): xác suất trong 1 độ lệch chuẩn là 0,6827; trong 2 độ lệch chuẩn là 0,9545; trên 8,9 là 0,0228. Quy tắc 95% ứng chính xác với 1,96 độ lệch chuẩn, nên con số 2,5% là làm tròn của 2,28%.",
       "Hai khoảng đúng (4 điểm). Ước lượng 2,5% đúng lập luận đối xứng (3 điểm). Ba giá trị chính xác từ NormalDist (3 điểm).",
       r'''from statistics import NormalDist

if __name__ == "__main__":
    d = NormalDist(6.5, 1.2)
    trong_1 = d.cdf(7.7) - d.cdf(5.3)
    trong_2 = d.cdf(8.9) - d.cdf(4.1)
    tren = 1 - d.cdf(8.9)
    print(f"{trong_1:.4f} {trong_2:.4f} {tren:.4f}")
    assert round(trong_1, 4) == 0.6827
    assert round(trong_2, 4) == 0.9545
    assert round(tren, 4) == 0.0228
    z = NormalDist().inv_cdf(0.975)
    print(f"95% ứng với {z:.2f} độ lệch chuẩn")
    assert round(z, 2) == 1.96
    print("OK")
'''),
    ex("van_dung", "code",
       "Kiểm chứng định lý giới hạn trung tâm. Tổng thể là thời gian chờ có phân phối mũ với trung bình 2 phút (lệch mạnh về phải, không chuẩn). Lấy 3 000 mẫu, mỗi mẫu n = 40 quan sát, tính trung bình từng mẫu. Kiểm tra: (a) trung bình của các trung bình mẫu gần 2; (b) độ lệch chuẩn của chúng gần σ/căn n; (c) khoảng 95% số trung bình mẫu nằm trong 1,96 sai số chuẩn quanh 2.",
       "Phân phối mũ có độ lệch chuẩn bằng trung bình. rng.expovariate(1/2) sinh một quan sát có trung bình 2.",
       "Bước 1: tổng thể có μ = 2 và σ = 2. Bước 2: sai số chuẩn lý thuyết của trung bình mẫu là σ/căn n = 2/căn 40, khoảng 0,316. Bước 3: sinh 3 000 trung bình mẫu; trung bình của chúng lệch 2 không quá 0,03; độ lệch chuẩn lệch 0,316 không quá 5%. Bước 4: đếm tỉ lệ trung bình mẫu nằm trong [2 − 1,96 × 0,316; 2 + 1,96 × 0,316]: nằm trong khoảng 93% tới 97%. Bước 5: kết luận: dù từng quan sát lệch mạnh, trung bình của 40 quan sát đã gần chuẩn; đây là cơ sở để dùng hệ số 1,96 khi lập khoảng tin cậy.",
       "Ba kiểm tra a, b, c đều đạt (6 điểm). Nêu đúng σ của phân phối mũ và công thức σ/căn n (2 điểm). Kết luận nối được với khoảng tin cậy (2 điểm).",
       r'''import math
import random
import statistics

if __name__ == "__main__":
    rng = random.Random(77)
    mu = sigma = 2.0
    n = 40
    tb_mau = [statistics.fmean(rng.expovariate(1 / mu) for _ in range(n)) for _ in range(3000)]
    se = sigma / math.sqrt(n)
    tb = statistics.fmean(tb_mau)
    do_lech = statistics.pstdev(tb_mau)
    trong = sum(1 for m in tb_mau if abs(m - mu) <= 1.96 * se) / len(tb_mau)
    print(f"trung bình {tb:.3f}, độ lệch chuẩn {do_lech:.3f} (lý thuyết {se:.3f}), trong khoảng 95%: {trong:.3f}")
    assert abs(tb - mu) < 0.03
    assert abs(do_lech - se) / se < 0.05
    assert 0.93 < trong < 0.97
    print("OK")
'''),
    ex("mo_rong", "code",
       "Mức tin cậy 95% nghĩa là gì? Kiểm bằng mô phỏng: tổng thể chuẩn có trung bình thật 50 và độ lệch chuẩn 8. Lặp 2 000 lần: lấy một mẫu n = 30, lập khoảng trung bình mẫu ± 1,96 × s/căn n với s là độ lệch chuẩn của chính mẫu đó, rồi ghi lại khoảng có chứa 50 hay không. (a) Tỉ lệ khoảng chứa giá trị thật là bao nhiêu? (b) Làm lại với n = 5: tỉ lệ thay đổi thế nào và vì sao?",
       "Dùng statistics.stdev (chia cho n − 1) cho độ lệch chuẩn mẫu. Với mẫu rất nhỏ, s ước lượng σ kém và hệ số 1,96 không còn đủ rộng.",
       "Bước 1: viết hàm ti_le_phu(n, so_lan, rng) trả về tỉ lệ khoảng chứa 50. Bước 2: với n = 30, tỉ lệ vào khoảng 94% (trong khoảng 92% tới 96,5%): gần mức danh nghĩa 95%. Bước 3: với n = 5, tỉ lệ tụt xuống quanh 88% (dưới 91%). Bước 4: lý do: khoảng được lập từ s của mẫu; với mẫu nhỏ, s dao động mạnh và thường thấp hơn σ, nên khoảng quá hẹp. Thống kê xử lý bằng phân phối t của Student với hệ số lớn hơn 1,96 (2,78 khi n = 5). Bước 5: diễn giải đúng: 95% là tỉ lệ các khoảng lập theo cách này chứa giá trị thật khi lặp lại thí nghiệm nhiều lần, không phải xác suất giá trị thật nằm trong một khoảng cụ thể đã tính xong.",
       "Tỉ lệ phủ với n = 30 trong khoảng cho phép (3 điểm). Tỉ lệ phủ với n = 5 thấp hơn rõ (3 điểm). Giải thích đúng nguyên nhân (2 điểm). Diễn giải đúng mức tin cậy (2 điểm).",
       r'''import math
import random
import statistics


def ti_le_phu(n, so_lan, rng, mu=50.0, sigma=8.0):
    phu = 0
    for _ in range(so_lan):
        mau = [rng.gauss(mu, sigma) for _ in range(n)]
        tb = statistics.fmean(mau)
        se = statistics.stdev(mau) / math.sqrt(n)
        if tb - 1.96 * se <= mu <= tb + 1.96 * se:
            phu += 1
    return phu / so_lan


if __name__ == "__main__":
    rng = random.Random(95)
    p30 = ti_le_phu(30, 2000, rng)
    p5 = ti_le_phu(5, 2000, rng)
    print(f"n = 30: {p30:.3f}; n = 5: {p5:.3f}")
    assert 0.92 < p30 < 0.965
    assert p5 < 0.91 and p5 < p30
    print("OK")
'''),
    ],
    ["Trung bình mẫu có phân phối gần chuẩn ngay cả khi tổng thể không chuẩn: cần điều kiện gì về cỡ mẫu?",
     "Khoảng tin cậy hẹp lại khi nào: tăng cỡ mẫu hay tăng mức tin cậy?",
     "Phát biểu nào đúng: 95% dữ liệu nằm trong khoảng tin cậy, hay 95% các khoảng lập theo cách này chứa giá trị thật?"]),

lesson("K3", 8, "Lấy mẫu và sai số chuẩn", 4,
    "Ước lượng được trung bình của tổng thể từ một mẫu duy nhất, kèm sai số chuẩn và khoảng tin cậy.",
    ["Phân biệt tổng thể với mẫu, tham số với ước lượng",
     "Lấy mẫu ngẫu nhiên đơn giản bằng random.sample",
     "Tính sai số chuẩn của trung bình bằng s chia căn n",
     "Lập khoảng tin cậy từ một mẫu duy nhất",
     "Nêu ảnh hưởng của cỡ mẫu và độ lệch của tổng thể"],
    lec(8, "lecture-8-sampling-and-standard-error", "Sampling and Standard Error",
        "Toàn bộ video Lecture 8; đọc slide Lecture 8 và chạy file mã trong Additional Files for Lecture 8 (ZIP gồm 1 file .csv và 1 file .py).", "soZv_KKax3E"),
    [fr("Python Docs: random", "https://docs.python.org/3/library/random.html",
        "Mục Functions for sequences (sample, choices, shuffle) và mục Examples",
        "Khác biệt giữa lấy mẫu không hoàn lại và có hoàn lại, cùng ví dụ bootstrap trong tài liệu.")],
    [("Lecture Slides and Files", FILES, "Dòng SES 8: slide và Additional Files for Lecture 8; chạy lại ví dụ lấy mẫu trên file .csv đi kèm"),
     ("Problem Set 4: Simulating the Spread of Disease and Bacteria Population", PSETS, "Phần ước lượng trung bình và khoảng tin cậy. " + PSET_NOTE)],
    [
    ex("nhan_biet", "tinh_toan",
       "Khảo sát 36 sinh viên về số giờ tự học mỗi tuần: trung bình mẫu 14,0 giờ, độ lệch chuẩn mẫu 6,0 giờ. (a) Tính sai số chuẩn của trung bình. (b) Lập khoảng tin cậy 95% cho số giờ tự học trung bình của toàn trường. (c) Muốn sai số chuẩn còn một nửa thì cần khảo sát bao nhiêu sinh viên?",
       "Sai số chuẩn = s/căn n. Khoảng 95% = trung bình ± 1,96 × sai số chuẩn.",
       "Bước 1: sai số chuẩn = 6,0/căn 36 = 1,0 giờ. Bước 2: khoảng 95%: 14,0 ± 1,96 × 1,0, tức từ 12,04 tới 15,96 giờ. Bước 3: sai số chuẩn tỉ lệ nghịch với căn n; muốn giảm một nửa phải tăng n lên 4 lần: 144 sinh viên. Kiểm tra: 6,0/căn 144 = 0,5. Lưu ý: khoảng này chỉ đáng tin nếu 36 sinh viên được chọn ngẫu nhiên từ toàn trường; mẫu lấy trong một lớp không đại diện cho cả trường.",
       "Sai số chuẩn đúng (3 điểm). Khoảng tin cậy đúng (3 điểm). Cỡ mẫu 144 kèm kiểm tra (3 điểm). Nêu điều kiện mẫu ngẫu nhiên (1 điểm).",
       r'''import math

if __name__ == "__main__":
    n, tb, s = 36, 14.0, 6.0
    se = s / math.sqrt(n)
    duoi, tren = tb - 1.96 * se, tb + 1.96 * se
    print(se, round(duoi, 2), round(tren, 2))
    assert se == 1.0
    assert (round(duoi, 2), round(tren, 2)) == (12.04, 15.96)
    n_moi = n * 4
    assert s / math.sqrt(n_moi) == se / 2 and n_moi == 144
    print("OK")
'''),
    ex("van_dung", "code",
       "Tổng thể là nhiệt độ cao nhất hằng ngày của một trạm trong 20 năm (7 300 giá trị, sinh giả lập trong lời giải bằng một hàm theo mùa cộng nhiễu). Chỉ được lấy một mẫu ngẫu nhiên 100 ngày. (a) Ước lượng nhiệt độ trung bình của tổng thể và sai số chuẩn từ mẫu đó. (b) Lập khoảng tin cậy 95%. (c) Vì đây là dữ liệu giả lập nên biết được đáp án: so sai số chuẩn ước lượng với độ lệch chuẩn của 1 000 trung bình mẫu thật.",
       "random.sample lấy mẫu không hoàn lại. Sai số chuẩn ước lượng từ một mẫu là stdev(mẫu)/căn n; độ lệch chuẩn thật của trung bình mẫu chỉ tính được khi có cả tổng thể.",
       "Bước 1: sinh tổng thể 7 300 giá trị: 24 + 8 × sin(2π × ngày/365) + nhiễu chuẩn có độ lệch chuẩn 3. Bước 2: lấy một mẫu 100 ngày, tính trung bình và s; sai số chuẩn ước lượng là s/10, khoảng 0,7 độ. Bước 3: khoảng 95% là trung bình mẫu ± 1,96 × sai số chuẩn; với seed trong file lời giải, khoảng này chứa trung bình thật của tổng thể. Bước 4: kiểm chứng: lấy 1 000 mẫu khác, tính độ lệch chuẩn của 1 000 trung bình mẫu; con số này lệch sai số chuẩn ước lượng không quá 20%. Kết luận: một mẫu duy nhất đủ để ước lượng cả giá trị trung bình lẫn độ không chắc chắn của nó.",
       "Ước lượng và khoảng tin cậy tính đúng công thức (4 điểm). Khoảng chứa trung bình thật (2 điểm). So sánh được sai số chuẩn ước lượng với độ lệch chuẩn thực nghiệm (4 điểm).",
       r'''import math
import random
import statistics


def tao_tong_the(rng, so_ngay=7300):
    return [24 + 8 * math.sin(2 * math.pi * d / 365) + rng.gauss(0, 3) for d in range(so_ngay)]


if __name__ == "__main__":
    rng = random.Random(8)
    tong_the = tao_tong_the(rng)
    mu = statistics.fmean(tong_the)

    mau = rng.sample(tong_the, 100)
    tb = statistics.fmean(mau)
    se = statistics.stdev(mau) / math.sqrt(len(mau))
    duoi, tren = tb - 1.96 * se, tb + 1.96 * se
    print(f"trung bình thật {mu:.2f}; ước lượng {tb:.2f} ± {1.96 * se:.2f} (sai số chuẩn {se:.3f})")
    assert duoi <= mu <= tren
    assert 0.55 < se < 0.75

    tb_nhieu_mau = [statistics.fmean(rng.sample(tong_the, 100)) for _ in range(1000)]
    do_lech_thuc = statistics.pstdev(tb_nhieu_mau)
    print(f"độ lệch chuẩn của 1000 trung bình mẫu: {do_lech_thuc:.3f}")
    assert abs(do_lech_thuc - se) / do_lech_thuc < 0.20
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cỡ mẫu bao nhiêu là đủ phụ thuộc vào độ lệch của tổng thể. So hai tổng thể cùng trung bình 10: (1) chuẩn, độ lệch chuẩn 10; (2) thu nhập giả lập phân phối mũ, lệch phải mạnh. Với cỡ mẫu 10 và 200, lặp 2 000 lần lập khoảng 95% từ một mẫu (trung bình ± 1,96 × s/căn n) và đo tỉ lệ khoảng chứa trung bình thật. Lập bảng 2 × 2 kết quả và rút ra khuyến nghị về cỡ mẫu.",
       "Với tổng thể lệch, mẫu nhỏ hiếm khi bắt được các giá trị rất lớn ở đuôi, nên cả trung bình mẫu lẫn s đều bị thấp.",
       "Bước 1: viết hàm ti_le_phu(sinh, n, so_lan, rng) với sinh là hàm tạo một quan sát. Bước 2: tổng thể chuẩn: n = 10 cho khoảng 91%, n = 200 cho khoảng 95%. Bước 3: tổng thể mũ: n = 10 chỉ khoảng 88%, n = 200 lên khoảng 94%. Bước 4: bảng cho thấy với cùng cỡ mẫu nhỏ, tổng thể lệch cho tỉ lệ phủ thấp hơn hẳn; khi mẫu đủ lớn cả hai tiến về 95%. Bước 5: khuyến nghị: trước khi tin khoảng tin cậy, vẽ histogram của mẫu; nếu lệch mạnh thì cần mẫu lớn hơn nhiều, cỡ vài trăm, thay vì vài chục.",
       "Hàm đo tỉ lệ phủ dùng chung cho hai tổng thể (3 điểm). Bốn tỉ lệ đúng xu hướng: mũ với n = 10 thấp nhất, n = 200 gần 95% ở cả hai (5 điểm). Khuyến nghị có nhắc việc xem phân phối của mẫu (2 điểm).",
       r'''import math
import random
import statistics


def ti_le_phu(sinh, mu, n, so_lan, rng):
    phu = 0
    for _ in range(so_lan):
        mau = [sinh(rng) for _ in range(n)]
        tb = statistics.fmean(mau)
        se = statistics.stdev(mau) / math.sqrt(n)
        if abs(tb - mu) <= 1.96 * se:
            phu += 1
    return phu / so_lan


if __name__ == "__main__":
    rng = random.Random(2028)
    chuan = lambda r: r.gauss(10, 10)
    mu_lech = lambda r: r.expovariate(1 / 10)
    bang = {(ten, n): ti_le_phu(sinh, 10, n, 2000, rng)
            for ten, sinh in (("chuẩn", chuan), ("mũ", mu_lech)) for n in (10, 200)}
    for (ten, n), p in bang.items():
        print(f"{ten:6} n = {n:>3}: {p:.3f}")
    assert bang[("mũ", 10)] < bang[("chuẩn", 10)] < 0.95
    assert bang[("mũ", 10)] < 0.90
    assert 0.93 < bang[("chuẩn", 200)] < 0.97
    assert 0.92 < bang[("mũ", 200)] < 0.97
    print("OK")
'''),
    ],
    ["Sai số chuẩn khác độ lệch chuẩn ở chỗ nào?",
     "Một mẫu 1 000 người lấy từ người theo dõi một trang mạng có ước lượng tốt cho cả nước không? Vì sao?",
     "Khi tổng thể lệch mạnh, điều gì nên làm trước khi báo cáo khoảng tin cậy?"]),

lesson("K3", 9, "Hiểu dữ liệu thực nghiệm: khớp đường cong và R²", 4,
    "Khớp được một mô hình tuyến tính hoặc đa thức vào dữ liệu đo và đánh giá độ khớp bằng R².",
    ["Phát biểu tiêu chí bình phương tối thiểu",
     "Khớp đa thức bằng numpy.polyfit và tính giá trị dự đoán bằng polyval",
     "Tính R² từ phần dư và diễn giải",
     "Đọc ý nghĩa vật lý của hệ số góc và hệ số chặn",
     "Vẽ dữ liệu cùng đường khớp để kiểm tra bằng mắt"],
    lec(9, "lecture-9-understanding-experimental-data", "Understanding Experimental Data",
        "Toàn bộ video Lecture 9; đọc slide Lecture 9 và chạy file mã trong Additional Files for Lecture 9 (ZIP gồm 4 file .txt và 1 file .py).", "vIFKGFl1Cn8"),
    [fr("NumPy Docs: numpy.polyfit", "https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html",
        "Phần mô tả tham số, ghi chú đầu trang và mục Examples",
        "Tài liệu chính thức của hàm dùng trong bài giảng; ghi chú đầu trang khuyên mã mới dùng Polynomial.fit trong numpy.polynomial."),
     fr("NumPy Docs: the absolute basics for beginners", "https://numpy.org/doc/stable/user/absolute_beginners.html",
        "Các mục từ How to import NumPy đến How to create a basic array",
        "Nền tảng về array của NumPy cho người mới chỉ quen list của Python.")],
    [("Problem Set 5: Modeling Global Warming", PSETS, "Phần khớp mô hình tuyến tính và tính R². " + PSET_NOTE),
     ("Lecture Slides and Files", FILES, "Dòng SES 9: slide và Additional Files for Lecture 9; chạy lại ví dụ với các file .txt đi kèm")],
    [
    ex("nhan_biet", "code",
       "Treo các quả cân lên một lò xo và đo độ giãn: khối lượng (kg) 0,1; 0,2; 0,3; 0,4; 0,5 ứng với độ giãn (m) 0,031; 0,058; 0,092; 0,119; 0,151. Theo định luật Hooke, lực F = m × 9,81 tỉ lệ với độ giãn: F = k × x. (a) Khớp đường thẳng x theo F bằng numpy.polyfit bậc 1. (b) Suy ra hằng số lò xo k. (c) Tính R² của mô hình.",
       "polyfit(F, x, 1) trả về hệ số góc và hệ số chặn. Hệ số góc của x theo F bằng 1/k. R² = 1 − tổng bình phương phần dư chia tổng bình phương độ lệch so với trung bình.",
       "Bước 1: tính F = m × 9,81 cho 5 điểm. Bước 2: a, b = np.polyfit(F, x, 1); a khoảng 0,0307 m/N, b khoảng −0,0001 m (gần 0, hợp với việc không treo gì thì không giãn). Bước 3: k = 1/a, khoảng 32,6 N/m. Bước 4: dự đoán x̂ = a × F + b; R² = 1 − Σ(x − x̂)²/Σ(x − x̄)², khoảng 0,9988: mô hình tuyến tính giải thích gần hết biến thiên của dữ liệu. Bước 5: kiểm tra đơn vị: a có đơn vị m/N, nên k = 1/a có đơn vị N/m, đúng đơn vị của hằng số lò xo.",
       "Khớp đúng và đọc đúng hai hệ số (3 điểm). k trong khoảng 32 tới 33 N/m (3 điểm). R² tính đúng công thức, trên 0,99 (3 điểm). Có kiểm tra đơn vị (1 điểm).",
       r'''import numpy as np


def r_binh_phuong(y, y_du_doan):
    y = np.asarray(y, dtype=float)
    du = y - np.asarray(y_du_doan, dtype=float)
    return 1 - np.sum(du ** 2) / np.sum((y - y.mean()) ** 2)


if __name__ == "__main__":
    m = np.array([0.1, 0.2, 0.3, 0.4, 0.5])
    x = np.array([0.031, 0.058, 0.092, 0.119, 0.151])
    F = m * 9.81
    a, b = np.polyfit(F, x, 1)
    k = 1 / a
    r2 = r_binh_phuong(x, np.polyval([a, b], F))
    print(f"a = {a:.4f} m/N, b = {b:.4f} m, k = {k:.1f} N/m, R² = {r2:.4f}")
    assert abs(a - 0.0307) < 0.0002 and abs(b) < 0.001
    assert 32 < k < 33
    assert 0.998 < r2 < 1
    print("OK")
'''),
    ex("van_dung", "code",
       "Tự cài khớp đường thẳng bằng bình phương tối thiểu, không dùng polyfit: viết hàm khop_duong_thang(x, y) trả về (hệ số góc, hệ số chặn) theo công thức đóng. Kiểm bằng cách so với numpy.polyfit trên 50 bộ dữ liệu ngẫu nhiên, và chứng minh bằng số rằng đường tìm được có tổng bình phương phần dư nhỏ hơn mọi đường lân cận.",
       "Hệ số góc = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)². Hệ số chặn = ȳ − hệ số góc × x̄.",
       "Bước 1: tính x̄, ȳ. Bước 2: hệ số góc a = Σ(xᵢ − x̄)(yᵢ − ȳ)/Σ(xᵢ − x̄)²; hệ số chặn b = ȳ − a × x̄. Bước 3: so với np.polyfit(x, y, 1) trên 50 bộ ngẫu nhiên: sai khác dưới 10⁻⁹. Bước 4: kiểm tính tối thiểu: với mỗi cặp (a ± 0,01; b ± 0,01), tổng bình phương phần dư đều lớn hơn tại (a, b). Bước 5: công thức đến từ việc cho đạo hàm của tổng bình phương phần dư theo a và theo b bằng 0; đây là bài toán cực trị hai biến mà Giải tích xử lý được.",
       "Công thức đúng (4 điểm). Khớp polyfit trên 50 bộ (3 điểm). Có kiểm tra tính tối thiểu bằng các đường lân cận (3 điểm).",
       r'''import random

import numpy as np


def khop_duong_thang(x, y):
    """Bình phương tối thiểu cho y = a*x + b. Trả về (a, b)."""
    n = len(x)
    x_tb = sum(x) / n
    y_tb = sum(y) / n
    tu = sum((xi - x_tb) * (yi - y_tb) for xi, yi in zip(x, y))
    mau = sum((xi - x_tb) ** 2 for xi in x)
    a = tu / mau
    return a, y_tb - a * x_tb


def tong_binh_phuong_du(x, y, a, b):
    return sum((yi - (a * xi + b)) ** 2 for xi, yi in zip(x, y))


if __name__ == "__main__":
    rng = random.Random(9)
    for _ in range(50):
        n = rng.randint(3, 30)
        x = [rng.uniform(-10, 10) for _ in range(n)]
        y = [2.5 * xi - 1 + rng.gauss(0, 2) for xi in x]
        a, b = khop_duong_thang(x, y)
        a_np, b_np = np.polyfit(x, y, 1)
        assert abs(a - a_np) < 1e-9 and abs(b - b_np) < 1e-9
        goc = tong_binh_phuong_du(x, y, a, b)
        for da in (-0.01, 0.01):
            for db in (-0.01, 0.01):
                assert tong_binh_phuong_du(x, y, a + da, b + db) > goc
    print(f"ví dụ cuối: a = {a:.3f}, b = {b:.3f}")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Một vật được ném lên, độ cao đo tại các thời điểm t = 0; 0,2; ...; 1,8 giây (dữ liệu giả lập trong lời giải: h = 1,5 + 9t − 4,9t² cộng nhiễu đo). (a) Khớp mô hình bậc 1 và bậc 2, tính R² của từng mô hình. (b) Từ mô hình bậc 2, ước lượng gia tốc trọng trường. (c) Vẽ dữ liệu, hai đường khớp và đồ thị phần dư của từng mô hình; lưu thành PNG. Dựa vào phần dư, giải thích vì sao mô hình bậc 1 sai dù R² của nó chưa hẳn thấp.",
       "Hệ số của t² trong mô hình bậc 2 bằng −g/2. Phần dư của mô hình đúng phải phân tán ngẫu nhiên quanh 0; phần dư có hình vòm là dấu hiệu thiếu số hạng bậc cao hơn.",
       "Bước 1: sinh dữ liệu với nhiễu chuẩn độ lệch chuẩn 0,05 m và seed cố định. Bước 2: polyfit bậc 1 và bậc 2; tính R² cho từng mô hình. Bậc 2 cho R² trên 0,99; bậc 1 thấp hơn hẳn. Bước 3: g ước lượng = −2 × hệ số của t², nằm trong khoảng 9,3 tới 10,3 m/s². Bước 4: vẽ hai Axes: trên là điểm đo cùng hai đường khớp, dưới là phần dư của hai mô hình. Bước 5: phần dư của bậc 1 có dạng vòm: âm ở hai đầu, dương ở giữa; tức sai số có hệ thống, không phải nhiễu. Phần dư của bậc 2 đổi dấu lộn xộn quanh 0. Kết luận: chọn mô hình không chỉ nhìn R²; phải xem phần dư và dựa vào hiểu biết vật lý (chuyển động ném có gia tốc không đổi nên độ cao là hàm bậc 2 của thời gian).",
       "Hai R² tính đúng, bậc 2 trên 0,99 (3 điểm). g trong khoảng 9,3 tới 10,3 (2 điểm). Hình có đủ dữ liệu, hai đường khớp, phần dư, nhãn trục, chú giải (3 điểm). Giải thích bằng dạng của phần dư (2 điểm).",
       r'''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def r_binh_phuong(y, y_du_doan):
    du = y - y_du_doan
    return 1 - np.sum(du ** 2) / np.sum((y - y.mean()) ** 2)


if __name__ == "__main__":
    rng = np.random.default_rng(10)
    t = np.arange(0, 2.0, 0.2)
    h = 1.5 + 9 * t - 4.9 * t ** 2 + rng.normal(0, 0.05, t.size)

    bac1 = np.polyfit(t, h, 1)
    bac2 = np.polyfit(t, h, 2)
    du1 = h - np.polyval(bac1, t)
    du2 = h - np.polyval(bac2, t)
    r2_1, r2_2 = r_binh_phuong(h, np.polyval(bac1, t)), r_binh_phuong(h, np.polyval(bac2, t))
    g = -2 * bac2[0]
    print(f"R² bậc 1 = {r2_1:.3f}, R² bậc 2 = {r2_2:.4f}, g ước lượng = {g:.2f} m/s²")
    assert r2_2 > 0.99 and r2_1 < r2_2 - 0.1
    assert 9.3 < g < 10.3
    assert du1[0] < 0 and du1[-1] < 0 and du1[len(t) // 2] > 0       # phần dư bậc 1 có dạng vòm
    assert np.abs(du2).max() < 0.2

    fig, (tren, duoi) = plt.subplots(2, 1, sharex=True, figsize=(6, 6))
    tm = np.linspace(0, 1.8, 100)
    tren.plot(t, h, "o", label="Đo")
    tren.plot(tm, np.polyval(bac1, tm), "--", label="Bậc 1")
    tren.plot(tm, np.polyval(bac2, tm), "-", label="Bậc 2")
    tren.set_ylabel("Độ cao (m)")
    tren.set_title("Ném thẳng đứng: dữ liệu và hai mô hình")
    tren.legend()
    duoi.axhline(0, linewidth=0.8)
    duoi.plot(t, du1, "s--", label="Phần dư bậc 1")
    duoi.plot(t, du2, "o-", label="Phần dư bậc 2")
    duoi.set_xlabel("Thời gian (s)")
    duoi.set_ylabel("Phần dư (m)")
    duoi.legend()
    fig.savefig("nem-thang-dung.png", dpi=120)
    print("OK")
'''),
    ],
    ["R² bằng 0,6 nói gì về mô hình? Có nói mô hình sai không?",
     "Vì sao tiêu chí là tổng bình phương phần dư chứ không phải tổng phần dư?",
     "Phần dư có hình vòm gợi ý phải sửa mô hình theo hướng nào?"]),

lesson("K3", 10, "Chọn mô hình: overfitting và cross-validation", 4,
    "Chọn được độ phức tạp của mô hình bằng dữ liệu kiểm tra tách riêng và nhận ra overfitting.",
    ["Giải thích vì sao R² trên dữ liệu huấn luyện luôn tăng theo bậc đa thức",
     "Tách dữ liệu thành tập huấn luyện và tập kiểm tra",
     "Nhận ra overfitting khi lỗi kiểm tra tăng trở lại",
     "Cài k-fold cross-validation để chọn bậc mô hình",
     "Nêu rủi ro khi ngoại suy ra ngoài miền dữ liệu"],
    lec(10, "lecture-10-understanding-experimental-data-cont", "Understanding Experimental Data (cont.)",
        "Toàn bộ video Lecture 10; đọc slide Lecture 10 và chạy file mã trong Additional Files for Lecture 10 (ZIP gồm 1 file .csv, 7 file .txt và 2 file .py).", "fQvg-hh9dUw"),
    [fr("NumPy Docs: numpy.polyfit", "https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html",
        "Phần mô tả tham số deg và giá trị trả về",
        "Ý nghĩa của bậc đa thức và cảnh báo của hàm khi bậc quá cao so với số điểm dữ liệu.")],
    [("Problem Set 5: Modeling Global Warming", PSETS, "Phần so sánh các mô hình bậc khác nhau trên dữ liệu huấn luyện và dữ liệu kiểm tra. " + PSET_NOTE),
     ("Lecture Slides and Files", FILES, "Dòng SES 10: slide và Additional Files for Lecture 10")],
    [
    ex("nhan_biet", "code",
       "Dữ liệu giả lập: 30 điểm theo y = 2 − 3x + 0,5x² cộng nhiễu, x đều trong [−4, 4]. Chia ngẫu nhiên 15 điểm huấn luyện, 15 điểm kiểm tra. Khớp đa thức bậc 1, 2, 4, 8, 12 trên tập huấn luyện. Lập bảng R² trên tập huấn luyện và trên tập kiểm tra cho từng bậc. Bậc nào overfit, dựa vào dấu hiệu nào?",
       "R² trên tập huấn luyện không bao giờ giảm khi tăng bậc, vì đa thức bậc cao chứa đa thức bậc thấp. Dấu hiệu overfit: R² huấn luyện cao mà R² kiểm tra thấp hơn rõ rệt.",
       "Bước 1: sinh dữ liệu với seed cố định, xáo chỉ số rồi chia đôi. Bước 2: với mỗi bậc, polyfit trên 15 điểm huấn luyện rồi tính R² trên cả hai tập. Bước 3: R² huấn luyện tăng dần theo bậc và tiến sát 1 ở bậc 12. Bước 4: R² kiểm tra cao nhất ở bậc 2, đúng bậc của quy luật sinh dữ liệu; từ bậc 8 trở lên nó giảm, và ở bậc 12 với bộ dữ liệu trong lời giải nó âm rất sâu, tức dự đoán tệ hơn cả việc đoán bằng trung bình. Đổi seed thì một lần chia riêng lẻ có thể cho bậc 4 nhỉnh hơn bậc 2; bài tập sau xử lý sự may rủi đó. Bước 5: bậc 8 và 12 overfit: mô hình uốn theo nhiễu của 15 điểm huấn luyện nên dự đoán sai trên điểm mới.",
       "Bảng R² đúng cho 5 bậc trên hai tập (4 điểm). Chỉ ra R² huấn luyện không giảm theo bậc (2 điểm). Chọn đúng bậc 2 theo tập kiểm tra (2 điểm). Giải thích overfit bằng việc khớp theo nhiễu (2 điểm).",
       r'''import warnings

import numpy as np


def r2(y, y_du_doan):
    return 1 - np.sum((y - y_du_doan) ** 2) / np.sum((y - y.mean()) ** 2)


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    x = np.linspace(-4, 4, 30)
    y = 2 - 3 * x + 0.5 * x ** 2 + rng.normal(0, 1.5, x.size)
    chi_so = rng.permutation(x.size)
    huan_luyen, kiem_tra = chi_so[:15], chi_so[15:]

    bang = {}
    for bac in (1, 2, 4, 8, 12):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")              # polyfit cảnh báo khi bậc cao so với số điểm
            he_so = np.polyfit(x[huan_luyen], y[huan_luyen], bac)
        bang[bac] = (r2(y[huan_luyen], np.polyval(he_so, x[huan_luyen])), r2(y[kiem_tra], np.polyval(he_so, x[kiem_tra])))
        print(f"bậc {bac:>2}: R² huấn luyện {bang[bac][0]:7.4f}, R² kiểm tra {bang[bac][1]:9.4f}")

    hl = [bang[b][0] for b in (1, 2, 4, 8, 12)]
    assert all(a <= b + 1e-9 for a, b in zip(hl, hl[1:]))          # không giảm theo bậc
    assert max(bang, key=lambda b: bang[b][1]) == 2                  # tập kiểm tra chọn bậc 2
    assert bang[12][0] > 0.99 and bang[12][1] < bang[2][1] - 0.2     # bậc 12 overfit
    print("OK")
'''),
    ex("van_dung", "code",
       "Một lần chia huấn luyện, kiểm tra có thể may rủi. Viết hàm chon_bac(x, y, cac_bac, so_lan, rng) lặp so_lan lần: chia ngẫu nhiên một nửa huấn luyện, một nửa kiểm tra, khớp từng bậc, cộng dồn sai số bình phương trung bình (MSE) trên tập kiểm tra. Hàm trả về bậc có MSE trung bình nhỏ nhất và dict MSE trung bình của từng bậc. Áp dụng cho dữ liệu của bài trước với các bậc 1 tới 6 và 100 lần chia.",
       "MSE = trung bình của (y − ŷ)². Dùng rng.permutation để xáo chỉ số mỗi lần lặp.",
       "Bước 1: tạo dict tong = {bac: 0.0}. Bước 2: mỗi lần lặp: xáo chỉ số, chia đôi, với mỗi bậc khớp trên nửa huấn luyện và cộng MSE của nửa kiểm tra vào tong. Bước 3: chia cho so_lan, trả về bậc có giá trị nhỏ nhất. Bước 4: kết quả chọn bậc 2; MSE trung bình của bậc 2 cùng cỡ với phương sai của nhiễu (1,5² = 2,25), là mức lỗi không mô hình nào giảm thêm được. Bước 5: bậc 1 có MSE lớn hơn nhiều vì thiếu số hạng bậc 2 (underfit); bậc 5 và 6 lớn hơn bậc 2 vì overfit. Lặp nhiều lần chia làm kết luận ít phụ thuộc vào một lần chia cụ thể.",
       "Hàm trả đúng bậc 2 (4 điểm). MSE của bậc 1 lớn hơn bậc 2 ít nhất 2 lần (2 điểm). MSE của bậc 6 lớn hơn bậc 2 (2 điểm). Phân biệt được underfit với overfit trong lời giải thích (2 điểm).",
       r'''import numpy as np


def chon_bac(x, y, cac_bac, so_lan, rng):
    tong = {bac: 0.0 for bac in cac_bac}
    nua = x.size // 2
    for _ in range(so_lan):
        chi_so = rng.permutation(x.size)
        hl, kt = chi_so[:nua], chi_so[nua:]
        for bac in cac_bac:
            he_so = np.polyfit(x[hl], y[hl], bac)
            tong[bac] += np.mean((y[kt] - np.polyval(he_so, x[kt])) ** 2)
    mse = {bac: t / so_lan for bac, t in tong.items()}
    return min(mse, key=mse.get), mse


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    x = np.linspace(-4, 4, 30)
    y = 2 - 3 * x + 0.5 * x ** 2 + rng.normal(0, 1.5, x.size)
    bac, mse = chon_bac(x, y, range(1, 7), 100, rng)
    for b, m in mse.items():
        print(f"bậc {b}: MSE kiểm tra trung bình {m:.2f}")
    assert bac == 2
    assert mse[1] > 2 * mse[2]
    assert mse[6] > mse[2]
    assert 1.5 < mse[2] < 4.0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài k-fold cross-validation: viết hàm k_fold_mse(x, y, bac, k, rng) chia dữ liệu thành k phần gần bằng nhau, lần lượt lấy một phần làm kiểm tra và k − 1 phần còn lại để khớp, trả về MSE trung bình. Áp dụng cho chuỗi nhiệt độ trung bình năm giả lập 1961 tới 2020 có xu hướng tăng tuyến tính 0,02 độ mỗi năm cộng nhiễu: dùng 5-fold để chọn giữa bậc 1, 2, 5. Sau đó dùng mô hình bậc 1 và bậc 5 khớp trên toàn bộ dữ liệu để dự đoán năm 2050, và giải thích vì sao hai dự đoán khác xa nhau.",
       "Đổi năm thành biến x = năm − 1990 trước khi khớp để các luỹ thừa không quá lớn. np.array_split chia một mảng chỉ số thành k phần.",
       "Bước 1: xáo chỉ số rồi np.array_split thành k phần. Bước 2: với mỗi phần, khớp trên các phần còn lại (np.concatenate), tính MSE trên phần đó; trả về trung bình k giá trị. Bước 3: 5-fold cho MSE của bậc 1 nhỏ nhất hoặc sát bậc 2, và bậc 5 lớn hơn bậc 1: dữ liệu không ủng hộ mô hình phức tạp hơn đường thẳng. Bước 4: khớp trên cả 60 năm rồi dự đoán năm 2050 (x = 60): bậc 1 cho khoảng 15,2 độ, gần giá trị của quy luật sinh dữ liệu là 14 + 0,02 × 60 = 15,2; bậc 5 trong lời giải cho khoảng 26,5 độ, lệch hơn 11 độ. Bước 5: trong miền dữ liệu, hai mô hình gần nhau; ngoài miền, các số hạng bậc cao của đa thức tăng rất nhanh nên dự đoán mất kiểm soát. Cross-validation chỉ đo được lỗi trong miền dữ liệu; ngoại suy còn cần lập luận về cơ chế sinh ra dữ liệu.",
       "k phần không trùng nhau và phủ hết dữ liệu (3 điểm). 5-fold cho bậc 5 kém hơn bậc 1 (3 điểm). Dự đoán 2050 của bậc 1 gần 15,2 và bậc 5 lệch nhiều hơn (2 điểm). Giải thích đúng rủi ro ngoại suy (2 điểm).",
       r'''import numpy as np


def k_fold_mse(x, y, bac, k, rng):
    phan = np.array_split(rng.permutation(x.size), k)
    mse = []
    for i in range(k):
        kt = phan[i]
        hl = np.concatenate([phan[j] for j in range(k) if j != i])
        he_so = np.polyfit(x[hl], y[hl], bac)
        mse.append(np.mean((y[kt] - np.polyval(he_so, x[kt])) ** 2))
    return float(np.mean(mse))


if __name__ == "__main__":
    rng = np.random.default_rng(2050)
    nam = np.arange(1961, 2021)
    x = (nam - 1990).astype(float)
    nhiet = 14 + 0.02 * x + rng.normal(0, 0.15, x.size)

    phan = np.array_split(rng.permutation(x.size), 5)
    assert sorted(np.concatenate(phan).tolist()) == list(range(60))      # phủ hết, không trùng

    mse = {bac: np.mean([k_fold_mse(x, nhiet, bac, 5, rng) for _ in range(20)]) for bac in (1, 2, 5)}
    for bac, m in mse.items():
        print(f"bậc {bac}: MSE 5-fold {m:.4f}")
    assert mse[5] > mse[1]
    assert mse[1] < 1.15 * min(mse.values())

    du_doan = {bac: float(np.polyval(np.polyfit(x, nhiet, bac), 60.0)) for bac in (1, 5)}
    dung = 14 + 0.02 * 60
    print(f"dự đoán 2050: bậc 1 {du_doan[1]:.2f}, bậc 5 {du_doan[5]:.2f}, quy luật sinh dữ liệu {dung:.2f}")
    assert abs(du_doan[1] - dung) < 0.3
    assert abs(du_doan[5] - dung) > abs(du_doan[1] - dung)
    print("OK")
'''),
    ],
    ["Vì sao không được chọn mô hình bằng R² trên chính dữ liệu đã dùng để khớp?",
     "Underfit và overfit khác nhau thế nào về lỗi huấn luyện và lỗi kiểm tra?",
     "Cross-validation cho biết gì và không cho biết gì về dự đoán ngoài miền dữ liệu?"]),
]
