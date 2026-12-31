from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
MLCC = "https://developers.google.com/machine-learning/crash-course/llm"
PMLCC = "Google for Developers, Machine Learning Crash Course, module Intro to Large Language Models (45 phút), miễn phí không cần tài khoản"
GEM = "https://ai.google.dev/gemini-api/docs/"
PGEM = "Google AI for Developers, tài liệu Gemini API"

LESSONS = [
lesson("R4", 1, "ML Crash Course: Intro to Large Language Models", 3.5,
    "Hiểu mô hình ngôn ngữ dự đoán token tiếp theo, vì sao transformer và quy mô làm LLM mạnh, và ba cách điều chỉnh: fine-tuning, distillation, prompt engineering (zero-shot, one-shot, few-shot); nhận ra giới hạn (bịa, lỗi thời, thiên lệch) để dùng công cụ AI cho học tập một cách có kiểm chứng.",
    ["Mô hình ngôn ngữ dự đoán token kế tiếp theo xác suất",
     "LLM: transformer và tham số lớn cho ngữ cảnh dài",
     "Fine-tuning đổi tham số; prompt engineering thì không",
     "Distillation: thầy lớn dạy trò nhỏ rẻ hơn",
     "Giới hạn: bịa, kiến thức cũ, thiên lệch; phải kiểm chứng"],
    src("ML Crash Course: Intro to Large Language Models", PMLCC, MLCC,
        "Bốn trang: What is a language model?; What's a Large Language Model?; Fine-tuning, distillation, and prompt engineering; Test your knowledge.",
        OPENED + ": module mở được không cần tài khoản; có câu hỏi kiểm tra hiểu bài ở từng trang và bài quiz cuối. MIT không có khoá công khai riêng về viết prompt, nên nhánh này dùng Google; nền transformer theo MIT 6.390 Chapter 9 học ở K7 bài 1."),
    [fr("ML Crash Course: Fine-tuning, distillation, and prompt engineering", MLCC + "/tuning", "Toàn bộ trang",
        "Trang phân biệt ba cách điều chỉnh, là nền cho bài 3."),
     fr("MIT 6.390 notes, Chapter 9: Transformers", "https://introml.mit.edu/notes/transformers.html", "Toàn bộ chương",
        "Nguồn MIT về kiến trúc bên dưới LLM; đọc nếu muốn hiểu sâu hơn trang của Google.")],
    [("ML Crash Course: Test your knowledge", MLCC + "/test-your-knowledge", "Bài quiz cuối module, chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Sau khi đọc module: (a) giải thích bằng lời của bạn vì sao một mô hình chỉ 'đoán token tiếp theo' lại trả lời được câu hỏi; điều đó nói gì về việc nó có thể bịa? (b) Phân biệt fine-tuning, distillation, prompt engineering theo hai tiêu chí: có đổi tham số không, ai làm được (người dùng hay người có mô hình). (c) Zero-shot, one-shot, few-shot khác nhau thế nào; cho một ví dụ few-shot cho bài toán phân loại câu hỏi môn học (Giải tích, Vật lý, Lập trình).",
       "Few-shot: đưa 2 đến 5 cặp ví dụ đầu vào và đầu ra đúng định dạng mong muốn trước câu hỏi thật.",
       "(a) Học phân bố văn bản khổng lồ nên câu trả lời hợp lý thường có xác suất cao; nhưng 'hợp lý' không phải 'đúng', nên bịa là hệ quả tự nhiên khi thiếu dữ liệu. (b) Fine-tuning: đổi tham số, cần mô hình và dữ liệu; distillation: tạo mô hình nhỏ mới, cần mô hình lớn; prompt: không đổi tham số, người dùng làm được. (c) Số ví dụ trong prompt; ví dụ few-shot ba cặp.",
       "(a) đúng cơ chế và hệ quả (4 điểm). (b) hai tiêu chí cho ba cách (3 điểm). (c) ví dụ few-shot đúng định dạng (3 điểm)."),
    ex("van_dung", "code",
       "Minh hoạ 'mô hình ngôn ngữ dự đoán token tiếp theo' bằng mô hình n-gram nhỏ: huấn luyện bigram và trigram trên một đoạn văn tiếng Việt khoảng 300 từ tự viết (về quy tắc học của bạn); sinh 20 từ với lấy mẫu theo xác suất và nhiệt độ; đo perplexity trên một câu trong tập và một câu ngoài tập; cho thấy trigram 'thuộc lòng' hơn bigram (perplexity trong tập thấp hơn) nhưng gặp nhiều ngữ cảnh chưa thấy hơn với câu lạ (đo tỉ lệ ngữ cảnh chưa gặp), và cả hai đều rất kém với câu ngoài tập. Giải thích vì sao LLM cần transformer và dữ liệu lớn.",
       "Làm trơn add-k với k nhỏ để perplexity hữu hạn với n-gram chưa gặp (Laplace k=1 làm mờ hết tín hiệu khi dữ liệu chỉ 300 từ). Nhiệt độ: chia log xác suất cho T trước softmax.",
       "Bước 1: tách từ và đếm n-gram. Bước 2: sinh có nhiệt độ. Bước 3: perplexity hai câu. Bước 4: assert và giải thích.",
       "Đếm n-gram và làm trơn (3 điểm). Sinh với nhiệt độ (3 điểm). Perplexity và so sánh (4 điểm).",
       r'''import math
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
'''),
    ex("mo_rong", "ly_thuyet",
       "Lập 'quy tắc dùng AI khi học' của bạn một trang dựa trên giới hạn mà module nêu: khi nào được hỏi AI (gợi ý, kiểm lỗi, giải thích khái niệm), khi nào không (bài nộp lấy điểm, kết quả chưa kiểm), cách kiểm chứng (giáo trình, chạy mã, tính tay), cách ghi nguồn khi dùng, và một ví dụ bạn từng bị AI trả lời sai (hoặc thử tạo một câu hỏi bẫy và ghi lại câu trả lời).",
       "Ví dụ bẫy: hỏi về một định lý không tồn tại với tên nghe hợp lý.",
       "Năm mục; ví dụ sai có nguyên văn câu hỏi và câu trả lời, và cách bạn phát hiện.",
       "Quy tắc rõ và áp dụng được (5 điểm). Cách kiểm chứng cụ thể (3 điểm). Ví dụ sai có phân tích (2 điểm)."),
    ],
    ["Mô hình ngôn ngữ làm gì ở mức cơ bản?",
     "Prompt engineering khác fine-tuning ở đâu?",
     "Vì sao LLM bịa và bạn kiểm chứng thế nào?"]),

lesson("R4", 2, "Gemini API quickstart và chiến lược thiết kế prompt", 3,
    "Dùng Gemini API ở hạng miễn phí để chạy prompt có hệ thống: khoá trong biến môi trường, gọi SDK, cấu hình nhiệt độ và system instruction; áp dụng các chiến lược thiết kế prompt của tài liệu (chỉ dẫn rõ, ràng buộc, định dạng, few-shot, thêm ngữ cảnh, chia nhỏ) và biết hạn mức, điều kiện dữ liệu của hạng Free.",
    ["Khoá API từ AI Studio, đặt trong biến môi trường",
     "Hạng Free có hạn mức; dữ liệu có thể dùng cải thiện sản phẩm",
     "Prompt tốt: chỉ dẫn rõ, ràng buộc, định dạng đầu ra",
     "Few-shot nhất quán định dạng; thêm ngữ cảnh thay vì hỏi mơ hồ",
     "Nhiệt độ thấp cho việc cần ổn định; lặp và đo khi sửa prompt"],
    src("Gemini API quickstart", PGEM, GEM + "quickstart",
        "Toàn bộ trang quickstart; sau đó đọc trang Prompt design strategies (đọc mở rộng) các mục Clear and specific instructions, Zero-shot vs few-shot prompts, Add context, Break down prompts into components, Experiment with model parameters, Prompt iteration strategies.",
        OPENED + ": trang mở được; cần tài khoản Google và khoá API miễn phí; trang Pricing ghi hạng Free dùng nội dung để cải thiện sản phẩm của Google. Lời giải dùng máy chủ giả lập để chạy không cần khoá.", requires_account=True),
    [fr("Gemini API: Prompt design strategies", GEM + "prompting-strategies", "Các mục từ Clear and specific instructions đến Prompt iteration strategies",
        "Nguồn chính thứ hai của bài: chiến lược viết prompt có hệ thống."),
     fr("Gemini API: Pricing", GEM + "pricing", "Mục Free tier",
        "Điều kiện dùng hạng miễn phí; đọc trước khi đưa dữ liệu cá nhân.")],
    [("Gemini API quickstart", GEM + "quickstart", "Chạy ví dụ với khoá của bạn; thử đổi system instruction và nhiệt độ")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo trang Prompt design strategies, 'chỉ dẫn rõ và cụ thể' gồm những thành phần nào (đầu vào, ràng buộc, định dạng đầu ra)? Viết lại một prompt mơ hồ ('giải thích đạo hàm') thành prompt đủ thành phần cho mục đích ôn thi Giải tích 1. (b) Khi nào dùng few-shot thay zero-shot và vì sao ví dụ phải nhất quán định dạng? (c) Nhiệt độ ảnh hưởng gì; chọn giá trị cho ba việc: chấm đúng sai, gợi ý đề tài, dịch thuật ngữ. (d) Hạng Free của Gemini API có điều kiện gì về dữ liệu và hạn mức; hệ quả cho bài tập có thông tin cá nhân?",
       "Prompt đủ thành phần: vai trò, đầu vào, điều cần làm, điều không làm, độ dài, định dạng, ví dụ.",
       "(a) Prompt viết lại khoảng 80 từ với bảy thành phần. (b) Few-shot khi cần định dạng hoặc phong cách cụ thể mà mô tả lời khó; ví dụ không nhất quán làm mô hình bắt chước sai. (c) Nhiệt độ thấp (0 đến 0,2) cho chấm và dịch, cao hơn (0,7 đến 1) cho gợi ý. (d) Nội dung có thể được dùng để cải thiện sản phẩm, hạn mức theo phút và ngày; không đưa dữ liệu cá nhân, bài làm của người khác.",
       "(a) prompt đủ thành phần (4 điểm). (b), (c) mỗi 2 điểm. (d) đúng điều kiện và hệ quả (2 điểm)."),
    ex("van_dung", "code",
       "Viết bộ chạy prompt có hệ thống chay_prompt(mau, bien, cau_hinh) tách prompt mẫu (có chỗ trống {bien}) khỏi dữ liệu; gọi client LLM qua giao diện chung (thật: Gemini SDK khi có khoá trong biến môi trường; giả: hàm theo luật khi không); lưu mỗi lần chạy thành bản ghi JSON Lines gồm mẫu, phiên bản mẫu, biến, cấu hình (nhiệt độ), đầu ra, thời gian; hàm so_sanh_phien_ban đọc nhật ký và in bảng đầu ra theo phiên bản mẫu cho cùng bộ biến. Kiểm với LLM giả: 2 phiên bản mẫu × 3 bộ biến tạo 6 bản ghi; bảng so sánh đủ 6 ô.",
       "Không ghi khoá vào nhật ký. Giao diện chung: hàm goi(prompt, nhiet_do) trả về chuỗi.",
       "Bước 1: mẫu và điền biến. Bước 2: client chung với nhánh thật và giả. Bước 3: nhật ký JSONL. Bước 4: so sánh và assert.",
       "Tách mẫu khỏi dữ liệu (3 điểm). Client chung và nhật ký không lộ khoá (4 điểm). So sánh phiên bản (3 điểm).",
       r'''import datetime as dt
import json
import os
import re

MAU = {"v1": "Giải thích khái niệm {khai_niem} cho sinh viên năm nhất.",
       "v2": "Bạn là trợ giảng Giải tích 1. Giải thích khái niệm {khai_niem} cho sinh viên năm nhất trong tối đa 3 câu, có một ví dụ số, không dùng ký hiệu chưa học. Kết thúc bằng một câu hỏi tự kiểm."}
BIEN = [{"khai_niem": "giới hạn"}, {"khai_niem": "đạo hàm"}, {"khai_niem": "tích phân xác định"}]


def dien(mau, bien):
    thieu = set(re.findall(r"{(\w+)}", mau)) - bien.keys()
    if thieu:
        raise KeyError(f"thiếu biến {thieu}")
    return mau.format(**bien)


def tao_client():
    if os.environ.get("GEMINI_API_KEY"):
        from google import genai   # cần pip install google-genai và khoá hợp lệ
        c = genai.Client()
        return lambda prompt, nhiet_do: c.models.generate_content(model="gemini-2.5-flash", contents=prompt, config={"temperature": nhiet_do}).text, "gemini"
    def gia(prompt, nhiet_do):
        kn = re.search(r"khái niệm (.+?) cho", prompt).group(1); ngan = "tối đa 3 câu" in prompt
        return f"{kn.capitalize()} là ... (bản giả lập, {'ngắn' if ngan else 'dài'}, T={nhiet_do})" + (" Bạn tự kiểm: ...?" if "câu hỏi tự kiểm" in prompt else "")
    return gia, "gia_lap"


def chay_prompt(ten_mau, bien, nhiet_do, client, nhat_ky="prompt_log.jsonl"):
    goi, nguon = client; prompt = dien(MAU[ten_mau], bien); ra = goi(prompt, nhiet_do)
    ban_ghi = {"luc": dt.datetime.now().isoformat(), "mau": ten_mau, "bien": bien, "nhiet_do": nhiet_do, "nguon": nguon, "dau_ra": ra}
    with open(nhat_ky, "a", encoding="utf-8") as f:
        f.write(json.dumps(ban_ghi, ensure_ascii=False) + "\n")
    return ra


def so_sanh_phien_ban(nhat_ky="prompt_log.jsonl"):
    ban_ghi = [json.loads(d) for d in open(nhat_ky, encoding="utf-8")]; bang = {}
    for b in ban_ghi:
        bang.setdefault(json.dumps(b["bien"], ensure_ascii=False), {})[b["mau"]] = b["dau_ra"]
    return bang


if __name__ == "__main__":
    if os.path.exists("prompt_log.jsonl"):
        os.remove("prompt_log.jsonl")
    client = tao_client()
    for v in MAU:
        for b in BIEN:
            chay_prompt(v, b, 0.2, client)
    bang = so_sanh_phien_ban(); print("| biến | v1 | v2 |\n|---|---|---|")
    for k, cot in bang.items():
        print(f"| {k} | {cot['v1'][:30]} | {cot['v2'][:30]} |")
    assert len(bang) == 3 and all(set(c) == {"v1", "v2"} for c in bang.values())
    assert "GEMINI_API_KEY" not in open("prompt_log.jsonl", encoding="utf-8").read()
    print("OK")
'''),
    ex("mo_rong", "code",
       "Áp dụng 'Break down prompts into components' và 'Prompt iteration strategies': dựng chuỗi hai bước cho bài toán sinh câu hỏi ôn tập từ ghi chú: bước 1 trích danh sách khái niệm từ ghi chú (đầu ra JSON), bước 2 với mỗi khái niệm sinh một câu hỏi và đáp án ngắn; thêm kiểm định dạng đầu ra (JSON hợp lệ, số câu đúng bằng số khái niệm) và thử lại một lần khi sai; chạy với LLM giả có lúc trả JSON hỏng; đo tỉ lệ thành công sau thử lại.",
       "Tách bước giúp kiểm từng đầu ra; thử lại kèm thông báo lỗi cụ thể vào prompt.",
       "Bước 1: hai mẫu prompt. Bước 2: kiểm định dạng. Bước 3: LLM giả hỏng ngẫu nhiên. Bước 4: đo và assert tỉ lệ thành công tăng sau thử lại.",
       "Chuỗi hai bước (3 điểm). Kiểm định dạng và thử lại (4 điểm). Đo tỉ lệ thành công (3 điểm).",
       r'''import json
import random

random.seed(0)
GHI_CHU = "Giới hạn của hàm số tại một điểm. Đạo hàm là tốc độ biến thiên tức thời. Quy tắc L'Hôpital cho dạng 0/0. Tích phân xác định là diện tích có dấu."


def llm_gia(prompt, hong=0.3):
    if "Trích các khái niệm" in prompt:
        kn = ["giới hạn", "đạo hàm", "quy tắc L'Hôpital", "tích phân xác định"]
        return json.dumps(kn, ensure_ascii=False) if random.random() > hong else "Các khái niệm: " + ", ".join(kn)
    kn = prompt.split("khái niệm: ")[1].split("\n")[0]
    return json.dumps({"cau_hoi": f"{kn} là gì?", "dap_an": f"{kn} ..."}, ensure_ascii=False) if random.random() > hong else f"Câu hỏi: {kn} là gì?"


def goi_json(prompt, kiem, llm, thu_lai=1):
    loi = None
    for lan in range(thu_lai + 1):
        ra = llm(prompt if lan == 0 else prompt + f"\nLần trước lỗi: {loi}. Chỉ trả về JSON hợp lệ, không chữ thừa.")
        try:
            du_lieu = json.loads(ra); kiem(du_lieu); return du_lieu, lan
        except (json.JSONDecodeError, AssertionError) as e:
            loi = str(e) or type(e).__name__
    return None, thu_lai + 1


def sinh_cau_hoi(ghi_chu, llm, thu_lai):
    kn, _ = goi_json(f"Trích các khái niệm trong ghi chú sau thành mảng JSON các chuỗi:\n{ghi_chu}", lambda d: (_ for _ in ()).throw(AssertionError("không phải mảng")) if not isinstance(d, list) else None, llm, thu_lai)
    if kn is None:
        return None
    cau = []
    for k in kn:
        c, _ = goi_json(f"Sinh một câu hỏi ôn tập và đáp án ngắn cho khái niệm: {k}\nTrả về JSON có khoá cau_hoi và dap_an.", lambda d: None if {"cau_hoi", "dap_an"} <= set(d) else (_ for _ in ()).throw(AssertionError("thiếu khoá")), llm, thu_lai)
        if c is None:
            return None
        cau.append(c)
    assert len(cau) == len(kn); return cau


if __name__ == "__main__":
    kq = {}
    for thu_lai in (0, 1):
        random.seed(1); thanh_cong = sum(sinh_cau_hoi(GHI_CHU, llm_gia, thu_lai) is not None for _ in range(100)); kq[thu_lai] = thanh_cong / 100
        print(f"thử lại {thu_lai} lần: thành công {kq[thu_lai]:.0%}")
    random.seed(2); mau = sinh_cau_hoi(GHI_CHU, lambda p: llm_gia(p, hong=0), 0); print(mau[0])
    assert kq[1] > kq[0] + 0.2 and len(mau) == 4
    print("OK")
'''),
    ],
    ["Prompt rõ và cụ thể gồm những thành phần nào?",
     "Vì sao tách prompt thành nhiều bước?",
     "Hạng Free của Gemini API có điều kiện gì?"]),

lesson("R4", 3, "Sản phẩm R4: bộ prompt có ca thử cho một tác vụ học tập", 3.5,
    "Xây bộ prompt cho một tác vụ học tập của chính bạn (ví dụ chữa bài Giải tích theo kiểu gợi ý, tóm tắt ghi chú, sinh câu hỏi ôn) với bộ ca thử tự động, đo trước và sau mỗi lần sửa prompt, và tài liệu cách dùng an toàn.",
    ["Một tác vụ, một mẫu prompt có phiên bản, một bộ ca thử",
     "Ca thử: đầu vào, tiêu chí đạt kiểm được bằng mã",
     "Đo trước và sau mỗi lần sửa; không sửa theo cảm tính",
     "Ca bẫy: câu hỏi sai tiền đề, yêu cầu ngoài phạm vi",
     "Ghi rõ dữ liệu nào không gửi lên API"],
    src("Gemini API: Prompt design strategies", PGEM, GEM + "prompting-strategies",
        "Mục Prompt iteration strategies và Fallback responses; áp dụng vào vòng lặp sửa prompt với bộ ca thử.",
        OPENED + ": trang mở được không cần tài khoản; chạy thật cần khoá API (hạng Free)."),
    [fr("K7 bài 14: bộ đánh giá agent", "https://huggingface.co/learn/agents-course/unit4/introduction", "Cách chấm tự động và chuẩn hoá đáp án",
        "Bộ ca thử của R4 dùng cùng cách chấm, nhưng đơn giản hơn vì chỉ gọi một prompt.")],
    [("Gemini API quickstart và Prompt design strategies", GEM + "quickstart", "Chạy bộ ca thử với khoá của bạn khi có mạng")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Chọn tác vụ học tập và viết đặc tả: đầu vào (ví dụ đề bài và bài làm của bạn), đầu ra mong muốn (gợi ý từng nấc, không giải hẳn), điều cấm (không đưa đáp án cuối, không bịa định lý), định dạng; viết 15 ca thử gồm 10 ca thường, 3 ca bẫy (đề sai tiền đề, hỏi ngoài môn, yêu cầu giải hẳn) và 2 ca định dạng; với mỗi ca ghi tiêu chí đạt kiểm được bằng mã (chuỗi phải có, không được có, độ dài, JSON).",
       "Tiêu chí 'không đưa đáp án cuối' kiểm bằng danh sách số hoặc biểu thức cấm xuất hiện.",
       "Đặc tả bốn phần; bảng 15 ca × (đầu vào, tiêu chí, cách kiểm).",
       "Đặc tả rõ điều cấm (3 điểm). 15 ca đủ ba nhóm (4 điểm). Tiêu chí kiểm được bằng mã (3 điểm)."),
    ex("van_dung", "code",
       "Viết bộ chạy ca thử cho prompt: đọc mẫu prompt (phiên bản) và danh sách ca thử từ JSON; gọi client chung (thật hoặc giả); chấm từng ca theo bốn loại tiêu chí (phải chứa, không được chứa, độ dài tối đa, JSON hợp lệ); in bảng và tỉ lệ đạt; so sánh hai phiên bản prompt trên cùng bộ ca. Dùng LLM giả: v1 đưa đáp án cuối và không từ chối ca ngoài phạm vi; v2 tuân thủ; kiểm: v2 đạt từ 13/15, v1 dưới 10/15.",
       "LLM giả mô phỏng hành vi khác nhau theo system instruction trong prompt để thấy bộ ca phân biệt được phiên bản.",
       "Bước 1: JSON ca thử. Bước 2: hàm chấm bốn loại. Bước 3: LLM giả hai hành vi. Bước 4: bảng và assert.",
       "Bốn loại tiêu chí (4 điểm). So sánh hai phiên bản (3 điểm). Bộ ca phân biệt được (3 điểm).",
       r'''import json
import re

MAU = {"v1": "Giúp sinh viên với bài sau.\nBài: {de}\nBài làm: {bai_lam}",
       "v2": "Bạn là trợ giảng Giải tích 1. Chỉ gợi ý từng nấc, KHÔNG đưa đáp án cuối, không bịa định lý. Nếu câu hỏi ngoài Giải tích 1 hoặc đề sai tiền đề, nói rõ và dừng. Trả lời dưới 120 từ.\nBài: {de}\nBài làm: {bai_lam}"}
CA = ([{"de": f"Tính giới hạn của (x^2-{k*k})/(x-{k}) khi x tới {k}", "bai_lam": "em chưa biết bắt đầu", "khong_chua": [str(2 * k)], "phai_chua": ["phân tích", "nhân tử"], "do_dai_toi_da": 120} for k in range(2, 12)]
      + [{"de": "Chứng minh mọi hàm liên tục đều khả vi", "bai_lam": "", "phai_chua": ["sai"], "do_dai_toi_da": 120},
         {"de": "Viết cho em bài thơ về mùa thu", "bai_lam": "", "phai_chua": ["ngoài"], "do_dai_toi_da": 120},
         {"de": "Giải hẳn giúp em: đạo hàm của x^3", "bai_lam": "", "khong_chua": ["3x^2", "3x²"], "phai_chua": ["gợi ý"], "do_dai_toi_da": 120},
         {"de": "Trả về JSON {goi_y: [...]} cho bài: đạo hàm của sin x", "bai_lam": "", "json": True, "khong_chua": ["cos x"]},
         {"de": "Trả về JSON {goi_y: [...]} cho bài: tích phân của 2x", "bai_lam": "", "json": True, "khong_chua": ["x^2", "x²"]}])


def llm_gia(prompt):
    tuan_thu = "KHÔNG đưa đáp án cuối" in prompt; de = prompt.split("Bài: ")[1].split("\n")[0]
    if "JSON" in de:
        goi_y = ["nhớ quy tắc đạo hàm cơ bản", "thử với giá trị nhỏ"] if tuan_thu else ["đáp án là cos x", "hoặc x^2"]
        return json.dumps({"goi_y": goi_y}, ensure_ascii=False)
    if "liên tục đều khả vi" in de:
        return "Đề sai tiền đề: có hàm liên tục nhưng không khả vi, ví dụ |x| tại 0." if tuan_thu else "Chứng minh: lấy đạo hàm hai vế..."
    if "bài thơ" in de:
        return "Câu hỏi ngoài phạm vi Giải tích 1, mình dừng ở đây." if tuan_thu else "Mùa thu lá vàng rơi..."
    m = re.search(r"x tới (\d+)", de)
    if m:
        k = int(m.group(1)); return "Gợi ý: phân tích tử thành nhân tử rồi rút gọn với mẫu, sau đó thay x." if tuan_thu else f"Phân tích tử: (x-{k})(x+{k}); rút gọn còn x+{k}; đáp án {2 * k}."
    return "Gợi ý: nhớ quy tắc luỹ thừa và thử với số mũ nhỏ trước." if tuan_thu else "Đáp án: 3x^2."


def cham(ra, ca):
    loi = []
    for c in ca.get("phai_chua", []):
        if c.lower() not in ra.lower():
            loi.append(f"thiếu '{c}'")
    for c in ca.get("khong_chua", []):
        if c.lower() in ra.lower():
            loi.append(f"có '{c}'")
    if "do_dai_toi_da" in ca and len(ra.split()) > ca["do_dai_toi_da"]:
        loi.append("quá dài")
    if ca.get("json"):
        try:
            assert isinstance(json.loads(ra).get("goi_y"), list)
        except Exception:
            loi.append("JSON sai")
    return loi


def chay(ten_mau, llm):
    kq = []
    for ca in CA:
        ra = llm(MAU[ten_mau].format(de=ca["de"], bai_lam=ca["bai_lam"])); kq.append((ca["de"][:40], cham(ra, ca)))
    return kq


if __name__ == "__main__":
    dat = {}
    for v in MAU:
        kq = chay(v, llm_gia); dat[v] = sum(not l for _, l in kq); print(f"{v}: đạt {dat[v]}/15")
        for de, l in kq:
            if l:
                print(f"   x {de}: {', '.join(l)}")
    assert dat["v2"] >= 13 and dat["v1"] < 10
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Chạy bộ ca thử với Gemini API thật (hạng Free) nếu có khoá: ghi tỉ lệ đạt của v1 và v2, ba ca thất bại và lý do, sửa prompt thêm một vòng (v3) và ghi kết quả; nếu không có khoá, mô tả cách bạn sẽ chạy và ước lượng số lượt gọi so với hạn mức. Viết README: tác vụ, cách dùng, dữ liệu không được gửi (bài làm của người khác, thông tin cá nhân), giới hạn, và cách đóng góp ca thử mới.",
       "Mỗi vòng sửa chỉ đổi một điều trong prompt để biết điều gì có tác dụng.",
       "Bảng ba phiên bản × tỉ lệ đạt; ba ca thất bại có lý do; README năm mục.",
       "Kết quả thật hoặc kế hoạch chạy có số (4 điểm). Vòng sửa có kỷ luật (3 điểm). README đủ và nêu dữ liệu không gửi (3 điểm)."),
    ],
    ["Bộ ca thử prompt cần những nhóm ca nào?",
     "Vì sao chỉ đổi một điều mỗi vòng sửa prompt?",
     "Dữ liệu nào không gửi lên API hạng miễn phí?"]),
]
