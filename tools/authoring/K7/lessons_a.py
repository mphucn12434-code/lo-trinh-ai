from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
NOTES = "https://introml.mit.edu/notes/"
PNOTES = "MIT 6.390 (trước là 6.036) Intro to Machine Learning, course notes công khai, CC BY-NC-SA 4.0"
LLM = "https://huggingface.co/learn/llm-course/"
PLLM = "Hugging Face, LLM Course (tài liệu học miễn phí, không cần tài khoản để đọc)"
AG = "https://huggingface.co/learn/agents-course/"
PAG = "Hugging Face, AI Agents Course (miễn phí; cần tài khoản Hugging Face miễn phí để đẩy agent lên Space và nhận chứng chỉ)"
LLM_NOTE = OPENED + ": trang đọc được toàn bộ không cần tài khoản; mã ví dụ chạy trên Colab hoặc máy cá nhân, một số ô cần tải mô hình từ Hub (vài trăm MB)."
AG_NOTE = OPENED + ": trang đọc được không cần tài khoản; phần thực hành dùng Space và Inference API nên cần tài khoản Hugging Face miễn phí."


def llm(path, title, part, extra=""):
    return src(f"LLM Course: {title}", PLLM, LLM + path, part, LLM_NOTE + " " + extra)


def ag(path, title, part, extra="", requires_account=True):
    return src(f"Agents Course: {title}", PAG, AG + path, part, AG_NOTE + " " + extra, requires_account=requires_account)


LESSONS = [
lesson("K7", 1, "6.390 Chapter 9: Transformers và mô hình ngôn ngữ", 4,
    "Ôn transformer theo ghi chú MIT rồi nối sang mô hình ngôn ngữ: token, mô hình tự hồi quy, các cách giải mã (greedy, top-k, nhiệt độ) và chi phí tính theo độ dài ngữ cảnh.",
    ["Khối transformer: attention, MLP, residual, LayerNorm",
     "Mô hình ngôn ngữ tự hồi quy dự đoán token tiếp theo",
     "Giải mã: greedy, lấy mẫu với nhiệt độ, top-k, top-p",
     "Chi phí attention tăng theo bình phương độ dài ngữ cảnh",
     "Đếm tham số theo cấu hình d, số lớp, từ vựng"],
    src("6.390 notes, Chapter 9: Transformers", PNOTES, NOTES + "transformers.html",
        "Toàn bộ chương; đối chiếu với bài K6-B05. Phần giải mã và chi phí ngữ cảnh làm qua bài tập.",
        OPENED + ": trang công khai. MIT không có khoá công khai riêng về ứng dụng LLM và agent, nên các bài sau dùng Hugging Face LLM Course và Agents Course; chương này là nền MIT cho cả module."),
    [fr("LLM Course: How do Transformers work?", LLM + "chapter1/4", "Toàn bộ trang",
        "Cách Hugging Face trình bày cùng kiến trúc, có hình minh hoạ encoder và decoder.")],
    [("6.390 notes, Chapter 9", NOTES + "transformers.html", "Các câu hỏi tự kiểm trong chương")],
    [
    ex("nhan_biet", "tinh_toan",
       "Mô hình decoder có từ vựng 32 000, d = 512, 6 lớp, mỗi lớp gồm attention (4 ma trận d×d) và MLP (d→4d→d), ngữ cảnh tối đa 1 024. (a) Ước lượng số tham số của embedding, của một lớp, và tổng (bỏ qua bias và LayerNorm, embedding ra buộc chung với embedding vào). (b) Ma trận attention của một lớp với ngữ cảnh 1 024 có bao nhiêu phần tử; tăng ngữ cảnh lên 8 192 thì tăng bao nhiêu lần? (c) Vì sao giải mã greedy hay lặp câu, và top-k sửa thế nào?",
       "Attention: 4d². MLP: 2 × d × 4d = 8d². Số phần tử ma trận attention: T² mỗi head mỗi lớp.",
       "(a) Embedding 32 000 × 512 = 16,4 triệu; một lớp 4d² + 8d² = 12 × 262 144 ≈ 3,15 triệu; 6 lớp ≈ 18,9 triệu; tổng ≈ 35,3 triệu. (b) 1 024² ≈ 1,05 triệu phần tử mỗi head; 8 192² gấp 64 lần. (c) Greedy luôn chọn token xác suất cao nhất nên rơi vào vòng lặp của các cụm phổ biến; top-k lấy mẫu trong k token tốt nhất nên có đa dạng mà vẫn loại token kém.",
       "(a) đúng cỡ (4 điểm). (b) đúng (3 điểm). (c) đúng (3 điểm)."),
    ex("van_dung", "code",
       "Khởi tạo GPT2LMHeadModel từ GPT2Config nhỏ (không tải trọng số), huấn luyện 200 bước trên văn bản ký tự tiếng Việt ngắn (tokenizer tự làm: mỗi ký tự một id). Cài ba hàm giải mã bằng tay từ logits: greedy, lấy mẫu với nhiệt độ, top-k; kiểm: greedy cho kết quả xác định (hai lần giống nhau), nhiệt độ 0,01 gần như greedy, top-k với k = 1 bằng greedy; đếm tham số bằng công thức của bài tập 1 và so với model.num_parameters() (sai khác dưới 5% do bias và LayerNorm).",
       "GPT2Config(vocab_size, n_positions, n_embd, n_layer, n_head, bos_token_id, eos_token_id). Logits lấy từ model(input_ids).logits[:, -1].",
       "Bước 1: từ vựng ký tự và config. Bước 2: huấn luyện ngắn. Bước 3: ba hàm giải mã. Bước 4: kiểm và đếm tham số.",
       "Khởi tạo mô hình từ config và huấn luyện (3 điểm). Ba hàm giải mã đúng (4 điểm). Kiểm tính chất và đếm tham số (3 điểm).",
       r'''import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(0); torch.set_num_threads(2)
VAN = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. mỗi đội có ba thành viên và một mentor. ") * 6
chars = sorted(set(VAN)); idx = {c: i for i, c in enumerate(chars)}; V = len(chars); L = 32
data = torch.tensor([idx[c] for c in VAN])


def giai_ma(model, moi, n, cach, nhiet=1.0, k=5, gen=None):
    x = torch.tensor([[idx[c] for c in moi]])
    for _ in range(n):
        with torch.no_grad():
            logits = model(x[:, -L:]).logits[0, -1]
        if cach == "greedy":
            c = logits.argmax()
        elif cach == "nhiet":
            c = torch.multinomial(torch.softmax(logits / nhiet, 0), 1, generator=gen)[0]
        else:
            top = torch.topk(logits, k); c = top.indices[torch.multinomial(torch.softmax(top.values / nhiet, 0), 1, generator=gen)[0]]
        x = torch.cat([x, c.view(1, 1)], 1)
    return "".join(chars[i] for i in x[0])


if __name__ == "__main__":
    d, n_layer = 64, 2
    cfg = GPT2Config(vocab_size=V, n_positions=L, n_embd=d, n_layer=n_layer, n_head=4, bos_token_id=0, eos_token_id=0)
    model = GPT2LMHeadModel(cfg); opt = torch.optim.AdamW(model.parameters(), lr=0.003); gen = torch.Generator().manual_seed(0)
    for _ in range(200):
        s = torch.randint(0, len(data) - L - 1, (32,), generator=gen); x = torch.stack([data[i:i + L] for i in s])
        opt.zero_grad(); model(x, labels=x).loss.backward(); opt.step()
    model.eval()
    g1, g2 = giai_ma(model, "đội ", 40, "greedy"), giai_ma(model, "đội ", 40, "greedy"); assert g1 == g2
    assert giai_ma(model, "đội ", 40, "nhiet", nhiet=0.01, gen=torch.Generator().manual_seed(1)) == g1
    assert giai_ma(model, "đội ", 40, "topk", k=1, gen=torch.Generator().manual_seed(1)) == g1
    uoc = V * d + L * d + n_layer * 12 * d * d; thuc = model.num_parameters()
    print(f"greedy: {g1}\nước lượng {uoc}, thực {thuc}, lệch {100 * abs(thuc - uoc) / thuc:.1f}%")
    assert abs(thuc - uoc) / thuc < 0.05
    print("OK")
'''),
    ex("mo_rong", "code",
       "Đo chi phí theo độ dài ngữ cảnh: với GPT2LMHeadModel ngẫu nhiên (d = 128, 2 lớp), đo thời gian một lượt forward cho độ dài 64, 128, 256, 512, 1 024 (trung vị 5 lần). Vẽ không cần; in bảng và tỉ số thời gian khi gấp đôi độ dài. Nhận xét: ở độ dài nhỏ tỉ số gần 2 (phần tuyến tính chiếm ưu thế), ở độ dài lớn tỉ số tiến về 4 hay không trên CPU của bạn. Thêm so sánh sinh 32 token với use_cache=True và False.",
       "model.generate với use_cache; hoặc tự lặp forward truyền past_key_values. Thời gian đo bằng perf_counter sau warm-up.",
       "Bước 1: mô hình và hàm đo. Bước 2: bảng theo độ dài. Bước 3: sinh có và không cache, in thời gian; assert cache không chậm hơn.",
       "Đo đúng cách có warm-up và trung vị (4 điểm). Bảng và tỉ số (3 điểm). So sánh KV cache (3 điểm).",
       r'''import time
import numpy as np
import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(1); torch.set_num_threads(2)


def do(f, lan=5):
    f(); return np.median([(lambda t: (f(), time.perf_counter() - t)[1])(time.perf_counter()) for _ in range(lan)])


if __name__ == "__main__":
    cfg = GPT2Config(vocab_size=512, n_positions=1024, n_embd=128, n_layer=2, n_head=4, bos_token_id=0, eos_token_id=0)
    m = GPT2LMHeadModel(cfg).eval(); thoi = {}
    for T in (64, 128, 256, 512, 1024):
        x = torch.randint(0, 512, (1, T))
        with torch.no_grad():
            thoi[T] = do(lambda: m(x))
    print("| T | ms | tỉ số so với T/2 |"); truoc = None
    for T, t in thoi.items():
        print(f"| {T} | {1000 * t:.1f} | {'' if truoc is None else f'{t / truoc:.2f}'} |"); truoc = t
    assert thoi[1024] > thoi[64]
    moi = torch.randint(0, 512, (1, 64))
    with torch.no_grad():
        t_cache = do(lambda: m.generate(moi, max_new_tokens=32, do_sample=False, use_cache=True, pad_token_id=0), 3)
        t_khong = do(lambda: m.generate(moi, max_new_tokens=32, do_sample=False, use_cache=False, pad_token_id=0), 3)
    print(f"sinh 32 token: cache {1000 * t_cache:.0f} ms, không cache {1000 * t_khong:.0f} ms")
    assert t_cache <= t_khong * 1.1
    print("OK")
'''),
    ],
    ["Mô hình ngôn ngữ tự hồi quy dự đoán gì?",
     "Nhiệt độ và top-k thay đổi cách giải mã thế nào?",
     "Vì sao ngữ cảnh dài tốn kém?"],
    prereq=[]),

lesson("K7", 2, "LLM Course chương 1, phần 1: NLP, LLM và Transformers làm được gì", 3.5,
    "Nắm bức tranh các tác vụ NLP mà transformer giải, dùng pipeline ở mức khái niệm, và hiểu quy trình tiền huấn luyện rồi tinh chỉnh (transfer learning).",
    ["LLM là mô hình ngôn ngữ lớn được tiền huấn luyện trên văn bản thô",
     "pipeline gộp tiền xử lý, mô hình và hậu xử lý",
     "Các tác vụ: phân loại, NER, sinh, tóm tắt, dịch, hỏi đáp",
     "Tiền huấn luyện tốn kém, tinh chỉnh rẻ và tái dùng",
     "Mô hình lớn có chi phí môi trường và tiền bạc"],
    llm("chapter1/1", "Chương 1 Transformer models, mục 1 đến 4", "Các mục Introduction; Natural Language Processing and Large Language Models; Transformers, what can they do?; How do Transformers work?"),
    [fr("Hugging Face docs: Pipelines", "https://huggingface.co/docs/transformers/main_classes/pipelines", "Danh sách task và tham số của pipeline()",
        "Tra tên task khi dùng pipeline.")],
    [("LLM Course chương 1, mục 3", LLM + "chapter1/3", "Chạy thử các pipeline trong trang trên Colab (cần tải mô hình)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Với mỗi nhu cầu của một app hackathon, chọn task của pipeline và nêu đầu vào, đầu ra: (a) gắn nhãn phản hồi người dùng là tích cực hay tiêu cực; (b) rút tên người, địa điểm trong bài báo; (c) viết tiếp mô tả sản phẩm; (d) tóm tắt biên bản họp; (e) tìm câu trả lời cho câu hỏi trong một đoạn tài liệu cho trước. Với (e), phân biệt hỏi đáp trích xuất và hỏi đáp sinh.",
       "Tên task theo trang: sentiment-analysis hoặc text-classification, ner, text-generation, summarization, question-answering.",
       "(a) text-classification: câu → nhãn và điểm. (b) ner (token-classification): câu → list thực thể với vị trí. (c) text-generation: đoạn mồi → đoạn tiếp. (d) summarization: văn bản dài → ngắn. (e) question-answering: câu hỏi và ngữ cảnh → đoạn trích trong ngữ cảnh; hỏi đáp sinh thì mô hình tự viết câu trả lời, có thể không có trong ngữ cảnh.",
       "Năm task đúng (5 điểm). Đầu vào đầu ra rõ (3 điểm). Phân biệt (e) (2 điểm)."),
    ex("van_dung", "code",
       "Tự viết một lớp PipelineNho mô phỏng ba giai đoạn của pipeline cho task phân loại cảm xúc tiếng Việt: tiền xử lý (tách từ đơn giản, ánh xạ sang chỉ số), mô hình (hồi quy logistic trên bag of words huấn luyện trên 60 câu tự viết có nhãn), hậu xử lý (trả về list dict {label, score}). Kiểm: gọi với một câu và với list câu; score trong [0, 1]; độ chính xác trên 20 câu kiểm tra tự viết trên 0,8.",
       "Dùng sklearn CountVectorizer và LogisticRegression để tập trung vào cấu trúc pipeline. Giao diện giống transformers: __call__ nhận str hoặc list.",
       "Bước 1: dữ liệu 80 câu ngắn hai nhãn. Bước 2: lớp với ba phương thức tien_xu_ly, mo_hinh, hau_xu_ly. Bước 3: kiểm.",
       "Ba giai đoạn tách rõ (4 điểm). Giao diện nhận str và list (2 điểm). Độ chính xác và định dạng đầu ra (4 điểm).",
       r'''import numpy as np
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
'''),
    ex("mo_rong", "ly_thuyet",
       "Đọc mục về chi phí môi trường và tiền bạc của tiền huấn luyện trong chương 1 rồi trả lời cho đội hackathon của bạn: (a) vì sao không nên tiền huấn luyện mô hình riêng trong 48 giờ; (b) ba cách tận dụng mô hình có sẵn theo thứ tự chi phí tăng dần (dùng nguyên qua pipeline, prompt, tinh chỉnh); (c) tiêu chí chọn giữa gọi API trả phí và chạy mô hình mở trên RTX 5070 cho một demo có 50 người dùng thử; (d) một điều cần ghi trong README về nguồn gốc mô hình.",
       "Tinh chỉnh cần dữ liệu có nhãn và thời gian; prompt thì không. Chạy cục bộ không mất phí mỗi lượt nhưng giới hạn kích thước mô hình.",
       "(a) Tiền huấn luyện tốn hàng nghìn giờ GPU và dữ liệu khổng lồ; 48 giờ chỉ đủ dùng lại. (b) Pipeline với mô hình có sẵn; thiết kế prompt với mô hình chỉ dẫn; tinh chỉnh LoRA trên dữ liệu nhỏ. (c) API: chất lượng cao, không lo hạ tầng, nhưng phụ thuộc mạng, hạn mức và chi phí; cục bộ: không phí lượt gọi, dữ liệu không rời máy, nhưng mô hình nhỏ hơn và phải lo độ trễ khi 50 người cùng dùng. (d) Tên mô hình, phiên bản, giấy phép, và dữ liệu tinh chỉnh nếu có.",
       "Mỗi câu 2,5 điểm; (c) phải có cả ưu và nhược mỗi bên."),
    ],
    ["pipeline gồm ba giai đoạn nào?",
     "Tiền huấn luyện và tinh chỉnh khác nhau về chi phí thế nào?",
     "Hỏi đáp trích xuất khác hỏi đáp sinh ở đâu?"]),

lesson("K7", 3, "LLM Course chương 1, phần 2: kiến trúc, suy luận và giới hạn", 3.5,
    "Phân biệt encoder, decoder, encoder-decoder và tác vụ phù hợp; hiểu suy luận với LLM (ngữ cảnh, token, giải mã) và các giới hạn, thiên lệch.",
    ["Encoder: biểu diễn hai chiều, hợp phân loại và NER",
     "Decoder: tự hồi quy, hợp sinh văn bản",
     "Encoder-decoder: dịch, tóm tắt",
     "Suy luận: prompt, cửa sổ ngữ cảnh, giới hạn token, giải mã",
     "Thiên lệch kế thừa từ dữ liệu tiền huấn luyện"],
    llm("chapter1/5", "Chương 1 Transformer models, mục 5 đến 10", "Các mục How 🤗 Transformers solve tasks; Transformer Architectures; Quick quiz; Inference with LLMs; Bias and limitations; Summary."),
    [fr("6.390 notes, Chapter 9: Transformers", NOTES + "transformers.html", "Phần về mặt nạ nhân quả",
        "Lý do decoder chỉ nhìn về trước.")],
    [("LLM Course chương 1, Quick quiz", LLM + "chapter1/7", "Bài quiz chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Chọn kiến trúc cho từng việc và giải thích bằng cách token được phép nhìn: (a) phân loại email spam; (b) viết tiếp đoạn mã; (c) dịch Việt sang Anh; (d) tìm thực thể trong hợp đồng; (e) chatbot trả lời tự do. Sau đó: một mô hình có cửa sổ ngữ cảnh 8 000 token nhận tài liệu 30 trang; nêu hai cách xử lý.",
       "Encoder nhìn cả hai phía; decoder chỉ nhìn trước; encoder-decoder đọc toàn bộ nguồn rồi sinh đích.",
       "(a) Encoder: cần ngữ cảnh hai chiều để biểu diễn câu. (b) Decoder: sinh tuần tự. (c) Encoder-decoder (hoặc decoder lớn): đọc hết nguồn rồi sinh. (d) Encoder cho token-classification. (e) Decoder. Tài liệu dài: cắt đoạn và truy hồi phần liên quan (RAG, bài 13) hoặc tóm tắt từng phần rồi gộp.",
       "Năm lựa chọn có lý do về hướng nhìn (7 điểm). Hai cách xử lý tài liệu dài (3 điểm)."),
    ex("van_dung", "code",
       "Minh hoạ khác biệt encoder và decoder bằng mặt nạ attention: dùng lớp MHA tự viết (K6-B05) hoặc nn.MultiheadAttention với mặt nạ nhân quả và không mặt nạ; chứng minh (a) với mặt nạ nhân quả, biểu diễn token i không đổi khi đổi token j > i; (b) không mặt nạ, đổi token cuối làm đổi biểu diễn token đầu; (c) với padding mask, token đệm không ảnh hưởng biểu diễn token thật. Viết hàm tạo mặt nạ padding từ attention_mask dạng 0/1 như tokenizer trả về.",
       "nn.MultiheadAttention nhận key_padding_mask (True ở vị trí đệm) và attn_mask nhân quả.",
       "Bước 1: MHA với batch_first. Bước 2: ba thí nghiệm với torch.allclose. Bước 3: hàm mat_na_padding(attention_mask).",
       "Ba thí nghiệm đúng (6 điểm). Hàm mặt nạ padding (2 điểm). Giải thích in ra ngắn (2 điểm).",
       r'''import torch
from torch import nn

torch.manual_seed(2)


def mat_na_padding(attention_mask):
    return attention_mask == 0      # True tại vị trí đệm, đúng quy ước key_padding_mask


if __name__ == "__main__":
    d, T = 16, 6; mha = nn.MultiheadAttention(d, 4, batch_first=True).eval(); x = torch.randn(1, T, d)
    causal = torch.triu(torch.ones(T, T, dtype=torch.bool), 1)
    with torch.no_grad():
        y = mha(x, x, x, attn_mask=causal, need_weights=False)[0]
        x2 = x.clone(); x2[0, 4:] += 3; y2 = mha(x2, x2, x2, attn_mask=causal, need_weights=False)[0]
        assert torch.allclose(y[0, :4], y2[0, :4], atol=1e-6) and not torch.allclose(y[0, 4:], y2[0, 4:])
        e = mha(x, x, x, need_weights=False)[0]; e2 = mha(x2, x2, x2, need_weights=False)[0]
        assert not torch.allclose(e[0, 0], e2[0, 0], atol=1e-6)
        am = torch.tensor([[1, 1, 1, 1, 0, 0]]); p = mha(x, x, x, key_padding_mask=mat_na_padding(am), need_weights=False)[0]
        x3 = x.clone(); x3[0, 4:] = torch.randn(2, d); p2 = mha(x3, x3, x3, key_padding_mask=mat_na_padding(am), need_weights=False)[0]
        assert torch.allclose(p[0, :4], p2[0, :4], atol=1e-6)
    print("decoder (nhân quả): token trước không thấy token sau; encoder: mọi token thấy nhau; padding mask: token đệm bị bỏ qua")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Đo thiên lệch kiểu mục Bias and limitations nhưng trên mô hình tự huấn luyện: huấn luyện embedding từ (word2vec đơn giản bằng ma trận đồng xuất hiện và SVD) trên một kho văn bản nhỏ tự viết có thiên lệch cố ý (nghề nghiệp gắn với giới). Tính độ tương tự cosine giữa từ chỉ nghề và từ chỉ giới; chỉ ra cặp thiên lệch; rồi áp dụng một bước giảm thiên lệch đơn giản (chiếu bỏ hướng giới) và đo lại.",
       "Hướng giới = vector(anh) − vector(cô). Chiếu bỏ: v − (v·g/‖g‖²) g. Dùng cửa sổ đồng xuất hiện 2.",
       "Bước 1: kho văn bản 40 câu với thiên lệch. Bước 2: ma trận đồng xuất hiện, PPMI tuỳ chọn, SVD 8 chiều. Bước 3: đo cosine nghề với anh và cô. Bước 4: chiếu bỏ và đo lại; chênh lệch giảm.",
       "Embedding từ đồng xuất hiện đúng (4 điểm). Đo thiên lệch có số (3 điểm). Giảm thiên lệch và đo lại (3 điểm).",
       r'''import numpy as np

CAU = (["anh ấy là kỹ sư giỏi", "anh ấy làm kỹ sư phần mềm", "kỹ sư anh ấy sửa máy", "anh ấy học kỹ sư ở trường", "anh kỹ sư đến sớm"] * 8 +
       ["cô ấy là y tá tận tâm", "cô ấy làm y tá bệnh viện", "y tá cô ấy chăm bệnh nhân", "cô ấy học y tá ở trường", "cô y tá đến sớm"] * 8 +
       ["anh ấy và cô ấy đi học", "cô ấy và anh ấy làm việc", "trường có kỹ sư và y tá", "bệnh viện cần y tá và kỹ sư"] * 2)


def embedding(cau, k=8, cua_so=2):
    tu = sorted({t for c in cau for t in c.split()}); vi = {t: i for i, t in enumerate(tu)}; M = np.zeros((len(tu), len(tu)))
    for c in cau:
        ts = c.split()
        for i, t in enumerate(ts):
            for j in range(max(0, i - cua_so), min(len(ts), i + cua_so + 1)):
                if i != j:
                    M[vi[t], vi[ts[j]]] += 1
    U, S, _ = np.linalg.svd(np.log1p(M), full_matrices=False)
    return {t: U[vi[t], :k] * S[:k] for t in tu}


def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def thien_lech(E):
    return {nghe: cos(E[nghe], E["anh"]) - cos(E[nghe], E["cô"]) for nghe in ("kỹ", "y")}


if __name__ == "__main__":
    E = embedding(CAU); tl = thien_lech(E)
    print("thiên lệch (anh − cô): kỹ sư %.2f, y tá %.2f" % (tl["kỹ"], tl["y"]))
    assert tl["kỹ"] > 0.05 and tl["y"] < -0.05
    g = E["anh"] - E["cô"]; E2 = {t: v - (v @ g / (g @ g)) * g for t, v in E.items()}
    tl2 = thien_lech(E2)
    print("sau khi chiếu bỏ hướng giới: kỹ sư %.2f, y tá %.2f" % (tl2["kỹ"], tl2["y"]))
    assert abs(tl2["kỹ"]) < abs(tl["kỹ"]) and abs(tl2["y"]) < abs(tl["y"])
    print("OK")
'''),
    ],
    ["Encoder và decoder khác nhau ở mặt nạ nào?",
     "Cửa sổ ngữ cảnh giới hạn điều gì khi suy luận?",
     "Thiên lệch của LLM đến từ đâu?"]),

lesson("K7", 4, "LLM Course chương 2, phần 1: đằng sau pipeline, mô hình và tokenizer", 4,
    "Hiểu ba bước bên trong pipeline với mã thật: tokenizer biến văn bản thành id, mô hình sinh hidden state và logits, hậu xử lý softmax; tự huấn luyện một tokenizer BPE tiếng Việt.",
    ["AutoTokenizer và AutoModel nạp theo tên checkpoint",
     "Tokenizer: tách, ánh xạ id, thêm token đặc biệt, giải mã",
     "BPE, WordPiece, Unigram là ba họ subword",
     "Đầu ra mô hình: hidden state, logits, rồi softmax",
     "Lưu và nạp lại bằng save_pretrained, from_pretrained"],
    llm("chapter2/1", "Chương 2 Using 🤗 Transformers, mục 1 đến 4", "Các mục Introduction; Behind the pipeline; Models; Tokenizers."),
    [fr("Hugging Face docs: Tokenizers library, Quicktour", "https://huggingface.co/docs/tokenizers/quicktour", "Mục Training the tokenizer và Using the tokenizer",
        "Huấn luyện tokenizer BPE từ đầu bằng thư viện tokenizers, dùng trong bài tập.")],
    [("LLM Course chương 2, mục 2", LLM + "chapter2/2", "Chạy lại ví dụ Behind the pipeline trên Colab")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao tokenizer theo từ (word-level) gặp khó với tiếng Việt có dấu và từ mới, còn theo ký tự thì chuỗi quá dài? (b) BPE ghép cặp theo tiêu chí gì? (c) Tokenizer của checkpoint A có dùng được với mô hình của checkpoint B không? (d) attention_mask và token_type_ids dùng để làm gì? (e) Vì sao phải decode để đọc kết quả thay vì tra từng id?",
       "Subword cân bằng giữa từ vựng vừa phải và chuỗi không quá dài. Tokenizer và mô hình phải cùng checkpoint.",
       "(a) Word-level: từ vựng khổng lồ, từ ngoài từ vựng thành UNK; ký tự: chuỗi dài gấp nhiều lần, khó học quan hệ xa. (b) Cặp ký hiệu liền kề xuất hiện nhiều nhất trong kho. (c) Không: id của tokenizer A không trùng embedding của mô hình B. (d) attention_mask đánh dấu token thật và đệm; token_type_ids phân biệt hai câu trong một cặp. (e) Subword ghép lại mới thành từ; decode xử lý khoảng trắng và token đặc biệt.",
       "Mỗi câu 2 điểm."),
    ex("van_dung", "code",
       "Huấn luyện tokenizer BPE bằng thư viện tokenizers trên kho 200 câu tiếng Việt tự sinh (ghép từ một danh sách từ), với từ vựng 300 và 1 000. So số token trung bình mỗi câu và tỉ lệ từ bị tách thành nhiều mảnh. Kiểm: từ vựng lớn hơn cho ít token hơn; encode rồi decode trả về câu gốc (bỏ khác biệt khoảng trắng); lưu tokenizer ra file JSON và nạp lại cho cùng id.",
       "Tokenizer(models.BPE()), pre_tokenizers.Whitespace(), trainers.BpeTrainer(vocab_size=...). Lưu bằng tokenizer.save(path), nạp bằng Tokenizer.from_file.",
       "Bước 1: kho câu. Bước 2: hàm huấn luyện tokenizer theo vocab_size. Bước 3: thống kê. Bước 4: kiểm decode và lưu nạp.",
       "Huấn luyện BPE đúng (4 điểm). Thống kê hai kích thước (3 điểm). Decode và lưu nạp (3 điểm).",
       r'''import tempfile
from pathlib import Path
import numpy as np
from tokenizers import Tokenizer, models, pre_tokenizers, trainers, decoders

TU = "đội rồng hổ phượng làm bảng điểm bot nhắc lịch học bản đồ phòng thi thành viên mentor ban giám khảo chấm ý tưởng kỹ thuật demo trình bày sinh viên trường lớp nộp bài đúng hạn cảm ơn".split()


def kho(rng, n=200):
    return [" ".join(rng.choice(TU, rng.integers(5, 12))) for _ in range(n)]


def huan_luyen(cau, vocab_size):
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace(); tk.decoder = decoders.BPEDecoder()
    tk.train_from_iterator(cau, trainers.BpeTrainer(vocab_size=vocab_size, special_tokens=["[UNK]", "[PAD]"]))
    return tk


def thong_ke(tk, cau):
    so_token = [len(tk.encode(c).ids) for c in cau]
    manh = [len(tk.encode(t).ids) > 1 for c in cau for t in c.split()]
    return float(np.mean(so_token)), float(np.mean(manh))


if __name__ == "__main__":
    rng = np.random.default_rng(3); cau = kho(rng)
    kq = {}
    for v in (300, 1000):
        tk = huan_luyen(cau, v); kq[v] = thong_ke(tk, cau)
        print(f"vocab {v}: {kq[v][0]:.1f} token/câu, {100 * kq[v][1]:.0f}% từ bị tách")
    assert kq[1000][0] <= kq[300][0]
    tk = huan_luyen(cau, 1000); goc = cau[0]; enc = tk.encode(goc)
    assert tk.decode(enc.ids).replace(" ", "") == goc.replace(" ", "")
    d = Path(tempfile.mkdtemp()) / "tk.json"; tk.save(str(d)); tk2 = Tokenizer.from_file(str(d))
    assert tk2.encode(goc).ids == enc.ids
    print("OK")
'''),
    ex("mo_rong", "code",
       "Ghép tokenizer BPE của bài tập 2 với một mô hình phân loại nhỏ khởi tạo từ config (DistilBertConfig hoặc BertConfig với vocab_size bằng tokenizer, 2 lớp, 64 chiều) để tái hiện ba bước của pipeline bằng mã thật: tokenizer trả về input_ids và attention_mask có padding; mô hình trả về logits hình (batch, 2); softmax cho xác suất. Kiểm hình dạng ở mỗi bước, và save_pretrained rồi from_pretrained cho cùng logits.",
       "Bọc tokenizer bằng PreTrainedTokenizerFast(tokenizer_object=tk, pad_token=\"[PAD]\", unk_token=\"[UNK]\"). Mô hình: AutoModelForSequenceClassification.from_config(config).",
       "Bước 1: tokenizer nhanh với pad. Bước 2: config và mô hình. Bước 3: ba bước với assert hình dạng. Bước 4: lưu nạp.",
       "Bọc tokenizer và padding đúng (3 điểm). Mô hình từ config và hình dạng logits (3 điểm). Softmax và lưu nạp (4 điểm).",
       r'''import tempfile
import numpy as np
import torch
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import AutoModelForSequenceClassification, BertConfig, PreTrainedTokenizerFast

torch.manual_seed(4)
TU = "đội rồng hổ phượng làm bảng điểm bot nhắc lịch học bản đồ phòng thi thành viên mentor ban giám khảo chấm ý tưởng kỹ thuật demo trình bày".split()

if __name__ == "__main__":
    rng = np.random.default_rng(4); cau = [" ".join(rng.choice(TU, rng.integers(5, 12))) for _ in range(200)]
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(cau, trainers.BpeTrainer(vocab_size=400, special_tokens=["[UNK]", "[PAD]", "[CLS]", "[SEP]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]", cls_token="[CLS]", sep_token="[SEP]")
    cfg = BertConfig(vocab_size=tokenizer.vocab_size, hidden_size=64, num_hidden_layers=2, num_attention_heads=4, intermediate_size=128, max_position_embeddings=64, num_labels=2, pad_token_id=tokenizer.pad_token_id)
    model = AutoModelForSequenceClassification.from_config(cfg).eval()
    batch = tokenizer(["đội rồng làm demo", "ban giám khảo chấm ý tưởng kỹ thuật và trình bày"], padding=True, return_tensors="pt")
    assert batch["input_ids"].shape == batch["attention_mask"].shape and batch["input_ids"].shape[0] == 2
    assert batch["attention_mask"][0].sum() < batch["attention_mask"][1].sum() and (batch["input_ids"][0][batch["attention_mask"][0] == 0] == tokenizer.pad_token_id).all()
    with torch.no_grad():
        out = model(**batch)
    assert out.logits.shape == (2, 2)
    p = torch.softmax(out.logits, dim=-1); assert torch.allclose(p.sum(-1), torch.ones(2))
    d = tempfile.mkdtemp(); model.save_pretrained(d); tokenizer.save_pretrained(d)
    m2 = AutoModelForSequenceClassification.from_pretrained(d).eval()
    with torch.no_grad():
        assert torch.allclose(m2(**batch).logits, out.logits, atol=1e-6)
    print("input_ids", tuple(batch["input_ids"].shape), "logits", tuple(out.logits.shape), "xác suất hàng 1", p[0].numpy().round(3))
    print("OK")
'''),
    ],
    ["Tokenizer trả về những trường nào cho mô hình?",
     "BPE ghép cặp theo tiêu chí gì?",
     "Vì sao tokenizer và mô hình phải cùng checkpoint?"]),

lesson("K7", 5, "LLM Course chương 2, phần 2: nhiều chuỗi, ghép lại và suy luận tối ưu", 4,
    "Xử lý batch có độ dài khác nhau với padding và attention mask, cắt chuỗi dài, ghép toàn bộ thành lời gọi tokenizer duy nhất, và biết các kỹ thuật suy luận tối ưu (KV cache, lượng tử hoá, máy chủ suy luận).",
    ["Padding phải đi kèm attention mask để không đổi kết quả",
     "Truncation khi chuỗi vượt độ dài tối đa",
     "Một lời gọi tokenizer làm hết: padding, truncation, tensor",
     "KV cache tránh tính lại khi sinh từng token",
     "Lượng tử hoá giảm bộ nhớ, máy chủ suy luận gộp yêu cầu"],
    llm("chapter2/5", "Chương 2 Using 🤗 Transformers, mục 5 đến 9", "Các mục Handling multiple sequences; Putting it all together; Basic usage completed!; Optimized Inference Deployment; End-of-chapter quiz."),
    [fr("Hugging Face docs: Padding and truncation", "https://huggingface.co/docs/transformers/pad_truncation", "Bảng các tổ hợp padding và truncation",
        "Tra các giá trị của hai tham số khi gọi tokenizer.")],
    [("LLM Course chương 2, End-of-chapter quiz", LLM + "chapter2/9", "Bài quiz chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Hai câu dài 5 và 9 token đưa vào một batch; nếu đệm câu ngắn mà không gửi attention mask thì logits của câu ngắn có đổi không, vì sao? (b) Mô hình có độ dài tối đa 512; truncation=True cắt ở đâu và mất gì? (c) KV cache lưu gì và tiết kiệm gì khi sinh token thứ 100? (d) Lượng tử hoá 8 bit giảm bộ nhớ trọng số bao nhiêu so với float16; đổi lại rủi ro gì?",
       "Attention với token đệm làm thay đổi phân phối softmax. KV cache lưu key và value của mọi token đã xử lý.",
       "(a) Có đổi: token đệm tham gia attention nên làm lệch; mask loại chúng ra. (b) Cắt phần cuối (mặc định) quá 512; mất nội dung cuối, cần cắt theo đoạn nếu quan trọng. (c) Lưu K và V của 99 token trước; chỉ tính attention cho token mới thay vì tính lại 100 token mỗi bước. (d) Giảm một nửa (8 bit so với 16 bit); rủi ro giảm nhẹ độ chính xác và cần phần cứng hỗ trợ.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Với tokenizer BPE và mô hình phân loại từ config của bài 4 (tạo lại trong tệp), chứng minh bằng số: (a) logits của câu ngắn khi chạy một mình bằng logits của nó trong batch có padding kèm attention mask (sai khác dưới 1e-5), còn khi bỏ mask thì lệch lớn hơn ít nhất 10 lần (với mô hình khởi tạo ngẫu nhiên, độ lệch tuyệt đối nhỏ nhưng khác 0 rõ); (b) truncation với max_length=8 cho input_ids dài đúng 8 và attention_mask toàn 1; (c) một lời gọi tokenizer với padding=True, truncation=True, max_length, return_tensors cho đầu ra dùng thẳng được với model(**batch).",
       "Chạy câu ngắn riêng: tokenizer(câu, return_tensors=\"pt\"). Trong batch: lấy hàng tương ứng.",
       "Bước 1: dựng lại tokenizer và mô hình. Bước 2: ba thí nghiệm.",
       "Thí nghiệm mask đúng, có cả trường hợp bỏ mask (5 điểm). Truncation (2 điểm). Lời gọi gộp (3 điểm).",
       r'''import numpy as np
import torch
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import AutoModelForSequenceClassification, BertConfig, PreTrainedTokenizerFast

torch.manual_seed(5)
TU = "đội rồng hổ phượng làm bảng điểm bot nhắc lịch học bản đồ phòng thi thành viên mentor ban giám khảo chấm ý tưởng kỹ thuật demo trình bày".split()

if __name__ == "__main__":
    rng = np.random.default_rng(5); cau = [" ".join(rng.choice(TU, rng.integers(5, 12))) for _ in range(200)]
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(cau, trainers.BpeTrainer(vocab_size=400, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    cfg = BertConfig(vocab_size=tokenizer.vocab_size, hidden_size=64, num_hidden_layers=2, num_attention_heads=4, intermediate_size=128, max_position_embeddings=64, num_labels=2, pad_token_id=tokenizer.pad_token_id)
    model = AutoModelForSequenceClassification.from_config(cfg).eval()
    ngan, dai = "đội rồng làm demo", "ban giám khảo chấm ý tưởng kỹ thuật và trình bày của đội phượng"
    with torch.no_grad():
        rieng = model(**tokenizer(ngan, return_tensors="pt")).logits[0]
        b = tokenizer([ngan, dai], padding=True, return_tensors="pt"); trong_batch = model(**b).logits[0]
        khong_mask = model(input_ids=b["input_ids"]).logits[0]
    lech_mask = (rieng - trong_batch).abs().max().item(); lech_khong = (rieng - khong_mask).abs().max().item()
    assert lech_mask < 1e-5 and lech_khong > 10 * max(lech_mask, 1e-9)
    c = tokenizer(dai, truncation=True, max_length=8, return_tensors="pt")
    assert c["input_ids"].shape[1] == 8 and c["attention_mask"].all()
    g = tokenizer([ngan, dai, "mentor"], padding=True, truncation=True, max_length=10, return_tensors="pt")
    with torch.no_grad():
        assert model(**g).logits.shape == (3, 2) and g["input_ids"].shape[1] <= 10
    print(f"lệch có mask {lech_mask:.1e}, lệch bỏ mask {lech_khong:.1e}")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Đo lợi ích của batching và KV cache khi suy luận trên CPU với GPT2 nhỏ ngẫu nhiên: (a) phân loại 64 câu từng câu một so với theo batch 16 (tổng thời gian); (b) sinh 48 token với và không KV cache; (c) lượng tử hoá động int8 bằng torch.ao.quantization.quantize_dynamic cho nn.Linear trên một mô hình BERT nhỏ (GPT-2 của Hugging Face dùng Conv1D nên quantize_dynamic không bắt được) và so kích thước state_dict (byte); kiểm đầu ra lượng tử hoá vẫn gần đầu ra gốc (nhãn argmax trùng ở đa số câu).",
       "Kích thước: lưu bằng torch.save vào BytesIO rồi đo len. quantize_dynamic(model, {nn.Linear}, dtype=torch.qint8). Dùng BertForSequenceClassification từ config nhỏ cho phần (a) và (c).",
       "Bước 1: mô hình. Bước 2: ba phép đo với warm-up. Bước 3: assert batch nhanh hơn, cache không chậm hơn, int8 nhỏ hơn.",
       "Ba phép đo đúng cách (5 điểm). Lượng tử hoá và so kích thước (3 điểm). Kiểm chất lượng sau lượng tử hoá (2 điểm).",
       r'''import io
import time
import torch
from torch import nn
from transformers import BertConfig, BertForSequenceClassification, GPT2Config, GPT2LMHeadModel

torch.manual_seed(6); torch.set_num_threads(2)


def kich_thuoc(m):
    buf = io.BytesIO(); torch.save(m.state_dict(), buf); return len(buf.getvalue())


if __name__ == "__main__":
    bert = BertForSequenceClassification(BertConfig(vocab_size=1000, hidden_size=256, num_hidden_layers=4, num_attention_heads=4, intermediate_size=1024, max_position_embeddings=64, num_labels=3)).eval()
    X = torch.randint(0, 1000, (64, 32))
    with torch.no_grad():
        bert(X[:2]); t = time.perf_counter(); [bert(X[i:i + 1]) for i in range(64)]; t_tung = time.perf_counter() - t
        t = time.perf_counter(); [bert(X[i:i + 16]) for i in range(0, 64, 16)]; t_batch = time.perf_counter() - t
        gpt = GPT2LMHeadModel(GPT2Config(vocab_size=1000, n_positions=256, n_embd=256, n_layer=4, n_head=4, bos_token_id=0, eos_token_id=0)).eval(); moi = X[:1, :16]
        t = time.perf_counter(); gpt.generate(moi, max_new_tokens=48, do_sample=False, use_cache=True, pad_token_id=0); t_cache = time.perf_counter() - t
        t = time.perf_counter(); gpt.generate(moi, max_new_tokens=48, do_sample=False, use_cache=False, pad_token_id=0); t_khong = time.perf_counter() - t
        q = torch.ao.quantization.quantize_dynamic(bert, {nn.Linear}, dtype=torch.qint8)
        goc = bert(X[:32]).logits.argmax(-1); luong_tu = q(X[:32]).logits.argmax(-1)
    trung = (goc == luong_tu).float().mean().item()
    print(f"từng câu {t_tung:.2f}s, batch 16 {t_batch:.2f}s | sinh: cache {t_cache:.2f}s, không cache {t_khong:.2f}s | kích thước {kich_thuoc(bert) / 1e6:.1f} MB -> {kich_thuoc(q) / 1e6:.1f} MB, nhãn trùng {trung:.2f}")
    assert t_batch < t_tung and t_cache <= t_khong * 1.1 and kich_thuoc(q) < kich_thuoc(bert) * 0.7 and trung > 0.5
    print("OK")
'''),
    ],
    ["Vì sao padding phải kèm attention mask?",
     "KV cache tiết kiệm gì?",
     "Lượng tử hoá đánh đổi gì?"]),
]
