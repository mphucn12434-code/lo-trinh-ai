from common import lesson, ex, fr
from lessons_a import llm, ag, LLM, AG

LESSONS = [
lesson("K7", 6, "LLM Course chương 3, phần 1: xử lý dữ liệu và Trainer API", 4.5,
    "Chuẩn bị dữ liệu bằng thư viện datasets (map, tokenization theo batch, data collator với dynamic padding) và tinh chỉnh một mô hình phân loại bằng Trainer với hàm tính chỉ số.",
    ["Dataset và DatasetDict, map với batched=True",
     "DataCollatorWithPadding đệm theo batch, không theo toàn tập",
     "TrainingArguments: learning rate, epoch, batch, eval strategy",
     "compute_metrics nhận logits và nhãn, trả dict",
     "Trainer gói vòng huấn luyện, đánh giá, lưu checkpoint"],
    llm("chapter3/1", "Chương 3 Fine-tuning a pretrained model, mục 1 đến 3", "Các mục Introduction; Processing the data; Fine-tuning a model with the Trainer API."),
    [fr("Hugging Face docs: Datasets, Process", "https://huggingface.co/docs/datasets/process", "Mục Map và Batch processing",
        "Tham số của map dùng khi tokenization.")],
    [("LLM Course chương 3, mục 3", LLM + "chapter3/3", "Chạy lại ví dụ Trainer trên Colab (cần tải mô hình và dữ liệu)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao đệm theo batch (dynamic padding) nhanh hơn đệm toàn tập về độ dài lớn nhất? (b) map với batched=True nhanh hơn vì sao khi dùng tokenizer nhanh? (c) Trainer cần những thành phần nào tối thiểu để chạy, và compute_metrics nhận gì? (d) Nếu eval loss giảm nhưng accuracy không tăng, nên nghi ngờ gì trong compute_metrics?",
       "Tokenizer nhanh xử lý list câu song song bằng Rust. Trainer cần model, args, train_dataset; eval_dataset và compute_metrics để đánh giá.",
       "(a) Mỗi batch chỉ đệm tới câu dài nhất trong batch nên ít token đệm, ít phép tính. (b) Tokenizer nhanh xử lý nhiều câu một lượt, tránh vòng lặp Python từng câu. (c) model, TrainingArguments, train_dataset, data_collator (hoặc processing_class); compute_metrics nhận EvalPrediction gồm predictions (logits) và label_ids. (d) Quên argmax trên logits, hoặc so sai trục, hoặc nhãn không khớp thứ tự.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Tạo Dataset từ dict với 400 câu tiếng Việt tổng hợp hai nhãn (dùng từ khoá đặc trưng cho mỗi nhãn), chia train/test bằng train_test_split, tokenization bằng map batched với tokenizer BPE tự huấn luyện (bài 4), DataCollatorWithPadding, Trainer với mô hình BERT nhỏ từ config (khởi tạo ngẫu nhiên nên cần nhiều epoch hơn tinh chỉnh thật), 8 epoch, compute_metrics tính accuracy. Kiểm: accuracy trên test sau huấn luyện trên 0,85 (dữ liệu dễ); lịch sử log có eval mỗi epoch; checkpoint được lưu vào thư mục tạm.",
       "TrainingArguments(output_dir=tmp, eval_strategy=\"epoch\", save_strategy=\"epoch\", report_to=\"none\", learning_rate=1e-3, num_train_epochs=8, per_device_train_batch_size=16). trainer.state.log_history chứa các bản ghi eval.",
       "Bước 1: dữ liệu và tokenizer. Bước 2: Dataset, map, collator. Bước 3: Trainer và huấn luyện. Bước 4: kiểm.",
       "Dataset và map batched đúng (3 điểm). Trainer với compute_metrics (4 điểm). Kiểm accuracy, log, checkpoint (3 điểm).",
       r'''import os
import tempfile
import numpy as np
import torch
from datasets import Dataset
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import (BertConfig, BertForSequenceClassification, DataCollatorWithPadding, PreTrainedTokenizerFast, Trainer, TrainingArguments)

torch.manual_seed(7); torch.set_num_threads(2)
CHUNG = "đội làm app cho lớp và trường với demo buổi chiều".split()
TOT = "mượt đẹp nhanh ổn định hữu ích rõ ràng".split(); XAU = "treo lỗi chậm rối crash sai".split()


def sinh(rng, n):
    cau, nhan = [], []
    for i in range(n):
        y = int(rng.integers(2)); tu = list(rng.choice(CHUNG, 5)) + list(rng.choice(TOT if y else XAU, 2)); rng.shuffle(tu)
        cau.append(" ".join(tu)); nhan.append(y)
    return {"text": cau, "label": nhan}


def compute_metrics(ep):
    return {"accuracy": float((ep.predictions.argmax(-1) == ep.label_ids).mean())}


if __name__ == "__main__":
    rng = np.random.default_rng(7); ds = Dataset.from_dict(sinh(rng, 400)).train_test_split(test_size=0.25, seed=7)
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(ds["train"]["text"], trainers.BpeTrainer(vocab_size=300, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    tok = ds.map(lambda b: tokenizer(b["text"], truncation=True, max_length=32), batched=True)
    cfg = BertConfig(vocab_size=tokenizer.vocab_size, hidden_size=64, num_hidden_layers=2, num_attention_heads=4, intermediate_size=128, max_position_embeddings=64, num_labels=2, pad_token_id=tokenizer.pad_token_id)
    model = BertForSequenceClassification(cfg); out = tempfile.mkdtemp()
    args = TrainingArguments(output_dir=out, eval_strategy="epoch", save_strategy="epoch", report_to="none", learning_rate=1e-3, num_train_epochs=8, per_device_train_batch_size=16, per_device_eval_batch_size=64, logging_steps=10, seed=7, use_cpu=True, save_total_limit=2)
    trainer = Trainer(model=model, args=args, train_dataset=tok["train"], eval_dataset=tok["test"], data_collator=DataCollatorWithPadding(tokenizer), processing_class=tokenizer, compute_metrics=compute_metrics)
    trainer.train(); kq = trainer.evaluate()
    evals = [l for l in trainer.state.log_history if "eval_accuracy" in l]
    print(f"accuracy test {kq['eval_accuracy']:.3f}; {len(evals)} lần eval; checkpoint: {sorted(d for d in os.listdir(out) if d.startswith('checkpoint'))}")
    assert kq["eval_accuracy"] > 0.85 and len(evals) >= 8 and any(d.startswith("checkpoint") for d in os.listdir(out))
    print("OK")
'''),
    ex("mo_rong", "code",
       "So sánh chi phí đệm: với tập 400 câu có độ dài token rất khác nhau (một số câu dài gấp 4), đếm tổng số token (kể cả đệm) mà mô hình phải xử lý trong một epoch khi (a) đệm toàn tập về độ dài lớn nhất, (b) dynamic padding theo batch 16 với dữ liệu trộn ngẫu nhiên, (c) dynamic padding sau khi sắp câu theo độ dài rồi chia batch. Kiểm: (c) ≤ (b) ≤ (a) và (a)/(c) ≥ 1,5.",
       "Tổng token = Σ_batch (batch_size × độ dài lớn nhất trong batch). Không cần huấn luyện.",
       "Bước 1: tokenizer và dữ liệu lệch độ dài. Bước 2: ba cách tính. Bước 3: assert.",
       "Ba cách tính đúng (6 điểm). Dữ liệu có độ dài lệch (2 điểm). Kết luận với tỉ số (2 điểm).",
       r'''import numpy as np
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

TU = "đội rồng hổ phượng làm bảng điểm bot nhắc lịch học bản đồ phòng thi thành viên mentor ban giám khảo chấm ý tưởng kỹ thuật demo trình bày".split()


def tong_token(do_dai, batch=16):
    return sum(batch * max(do_dai[i:i + batch]) for i in range(0, len(do_dai), batch))


if __name__ == "__main__":
    rng = np.random.default_rng(8)
    cau = [" ".join(rng.choice(TU, int(rng.integers(4, 10)) * (4 if rng.random() < 0.2 else 1))) for _ in range(400)]
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(cau, trainers.BpeTrainer(vocab_size=300, special_tokens=["[UNK]", "[PAD]"]))
    do_dai = [len(tk.encode(c).ids) for c in cau]
    a = len(do_dai) * max(do_dai)
    b = tong_token([do_dai[i] for i in rng.permutation(len(do_dai))])
    c = tong_token(sorted(do_dai))
    print(f"đệm toàn tập {a}, dynamic trộn {b}, dynamic sắp theo độ dài {c}; a/c = {a / c:.2f}")
    assert c <= b <= a and a / c >= 1.5
    print("OK")
'''),
    ],
    ["Dynamic padding tiết kiệm gì?",
     "compute_metrics nhận gì và trả gì?",
     "Trainer lưu checkpoint khi nào?"]),

lesson("K7", 7, "LLM Course chương 3 phần 2 và chương 4: vòng huấn luyện đầy đủ, đường cong học, chia sẻ mô hình", 4.5,
    "Viết vòng huấn luyện thuần PyTorch với scheduler và accelerate ở mức ý tưởng, đọc đường cong học để chẩn đoán, rồi đóng gói mô hình với model card để chia sẻ trên Hub.",
    ["Vòng huấn luyện tay: dataloader, optimizer, scheduler, eval",
     "Đường cong học: healthy, overfit, underfit, bất ổn",
     "save_pretrained và push_to_hub",
     "Model card ghi mục đích, dữ liệu, chỉ số, giới hạn",
     "Giấy phép mô hình và dữ liệu"],
    llm("chapter3/4", "Chương 3 mục 4 đến 7 và chương 4 Sharing models and tokenizers", "Các mục A full training loop; Understanding Learning Curves; Fine-tuning, Check!; End-of-chapter quiz; rồi chương 4: The Hugging Face Hub; Using pretrained models; Sharing pretrained models; Building a model card."),
    [fr("Hugging Face docs: Model Cards", "https://huggingface.co/docs/hub/model-cards", "Mục Model card metadata và các phần của model card",
        "Mẫu các mục cần có khi viết model card trong bài tập.")],
    [("LLM Course chương 3, End-of-chapter quiz", LLM + "chapter3/7", "Bài quiz chấm trên trang"),
     ("LLM Course chương 4, End-of-chapter quiz", LLM + "chapter4/6", "Bài quiz chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Mục Understanding Learning Curves mô tả vài hình dạng đường cong. Với mỗi tình huống, chẩn đoán và đề xuất một thay đổi: (a) train loss giảm đều, eval loss giảm rồi tăng từ epoch 3; (b) cả hai loss cao và phẳng; (c) train loss dao động mạnh giữa các bước; (d) eval accuracy nhảy giữa 0,5 và 0,9 giữa các lần đánh giá. Thêm: model card của bạn cần ghi gì ở mục giới hạn nếu mô hình chỉ huấn luyện trên dữ liệu tổng hợp?",
       "Lịch learning rate giảm dần và warm-up làm mượt. Tập eval quá nhỏ gây nhảy.",
       "(a) Overfit: dừng sớm ở epoch 3, thêm regularization hoặc dữ liệu. (b) Underfit: tăng learning rate hoặc kích thước mô hình, kiểm dữ liệu và nhãn. (c) Learning rate quá lớn hoặc batch quá nhỏ: giảm lr, thêm warm-up, tăng batch. (d) Tập eval quá nhỏ hoặc lệch: tăng kích thước eval, cố định seed khi chia. Model card: nêu dữ liệu tổng hợp, không đại diện ngôn ngữ thật, không dùng cho quyết định quan trọng.",
       "Bốn chẩn đoán kèm thay đổi (8 điểm). Mục giới hạn (2 điểm)."),
    ex("van_dung", "code",
       "Viết vòng huấn luyện thuần PyTorch cho mô hình phân loại BERT nhỏ của bài 6 (tạo lại dữ liệu): DataLoader với collator, AdamW, scheduler tuyến tính có warm-up (get_scheduler của transformers), đánh giá cuối mỗi epoch, ghi train loss theo bước và eval loss, accuracy theo epoch vào list. Kiểm: learning rate đạt đỉnh sau warm-up rồi giảm về 0; eval accuracy cuối trên 0,85 (8 epoch, mô hình khởi tạo ngẫu nhiên); hàm chan_doan(lich_su) trả về một trong các nhãn healthy, overfit, underfit theo luật đơn giản bạn định nghĩa.",
       "get_scheduler(\"linear\", optimizer, num_warmup_steps, num_training_steps). Ghi scheduler.get_last_lr() mỗi bước để kiểm.",
       "Bước 1: dữ liệu, tokenizer, mô hình. Bước 2: vòng huấn luyện với scheduler. Bước 3: lịch sử và chẩn đoán. Bước 4: kiểm.",
       "Vòng huấn luyện đúng với scheduler và eval (5 điểm). Lịch sử đủ ba đại lượng (2 điểm). Kiểm learning rate và hàm chẩn đoán (3 điểm).",
       r'''import numpy as np
import torch
from datasets import Dataset
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from torch.utils.data import DataLoader
from transformers import BertConfig, BertForSequenceClassification, DataCollatorWithPadding, PreTrainedTokenizerFast, get_scheduler

torch.manual_seed(9); torch.set_num_threads(2)
CHUNG = "đội làm app cho lớp và trường với demo buổi chiều".split(); TOT = "mượt đẹp nhanh ổn định hữu ích rõ ràng".split(); XAU = "treo lỗi chậm rối crash sai".split()


def sinh(rng, n):
    cau, nhan = [], []
    for _ in range(n):
        y = int(rng.integers(2)); tu = list(rng.choice(CHUNG, 5)) + list(rng.choice(TOT if y else XAU, 2)); rng.shuffle(tu); cau.append(" ".join(tu)); nhan.append(y)
    return {"text": cau, "label": nhan}


def chan_doan(ls):
    tr, ev = ls["train_loss_epoch"], ls["eval_loss"]
    if ev[-1] > min(ev) + 0.05 and tr[-1] < tr[0]:
        return "overfit"
    if ev[-1] > 0.5 and tr[-1] > 0.5:
        return "underfit"
    return "healthy"


if __name__ == "__main__":
    rng = np.random.default_rng(9); ds = Dataset.from_dict(sinh(rng, 400)).train_test_split(test_size=0.25, seed=9)
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(ds["train"]["text"], trainers.BpeTrainer(vocab_size=300, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    tok = ds.map(lambda b: tokenizer(b["text"], truncation=True, max_length=32), batched=True, remove_columns=["text"]).rename_column("label", "labels")
    coll = DataCollatorWithPadding(tokenizer); ltr = DataLoader(tok["train"], batch_size=16, shuffle=True, collate_fn=coll); lte = DataLoader(tok["test"], batch_size=64, collate_fn=coll)
    model = BertForSequenceClassification(BertConfig(vocab_size=tokenizer.vocab_size, hidden_size=64, num_hidden_layers=2, num_attention_heads=4, intermediate_size=128, max_position_embeddings=64, num_labels=2, pad_token_id=tokenizer.pad_token_id))
    epochs = 8; opt = torch.optim.AdamW(model.parameters(), lr=1e-3); tong_buoc = epochs * len(ltr)
    sch = get_scheduler("linear", opt, num_warmup_steps=tong_buoc // 10, num_training_steps=tong_buoc)
    ls = {"train_loss": [], "lr": [], "train_loss_epoch": [], "eval_loss": [], "eval_acc": []}
    for ep in range(epochs):
        model.train(); losses = []
        for b in ltr:
            out = model(**b); out.loss.backward(); opt.step(); sch.step(); opt.zero_grad(); losses.append(out.loss.item()); ls["lr"].append(sch.get_last_lr()[0])
        ls["train_loss"] += losses; ls["train_loss_epoch"].append(float(np.mean(losses)))
        model.eval(); el, dung, n = 0.0, 0, 0
        with torch.no_grad():
            for b in lte:
                out = model(**b); el += out.loss.item() * len(b["labels"]); dung += (out.logits.argmax(-1) == b["labels"]).sum().item(); n += len(b["labels"])
        ls["eval_loss"].append(el / n); ls["eval_acc"].append(dung / n)
    lr = np.array(ls["lr"]); dinh = lr.argmax()
    print(f"lr đỉnh tại bước {dinh}/{len(lr)}, lr cuối {lr[-1]:.2e}; eval acc {ls['eval_acc']}; chẩn đoán: {chan_doan(ls)}")
    assert dinh == tong_buoc // 10 - 1 and lr[-1] < 1e-6 and ls["eval_acc"][-1] > 0.85 and chan_doan(ls) in ("healthy", "overfit", "underfit")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm tao_model_card(thong_tin) sinh README.md theo cấu trúc model card của Hub: khối metadata YAML (language, license, tags, metrics), các mục Mô tả, Mục đích và giới hạn, Dữ liệu huấn luyện, Quy trình huấn luyện (siêu tham số), Kết quả (bảng), Thiên lệch và rủi ro, Cách dùng (đoạn mã). Lưu cùng save_pretrained của mô hình và tokenizer vào một thư mục; kiểm thư mục có config.json, model.safetensors (hoặc pytorch_model.bin), tokenizer.json, README.md; kiểm README có đủ 7 mục và YAML hợp lệ (yaml.safe_load).",
       "Metadata YAML nằm giữa hai dòng ---. Đọc lại bằng yaml từ thư viện PyYAML (có sẵn với transformers).",
       "Bước 1: hàm sinh markdown. Bước 2: mô hình và tokenizer nhỏ, lưu. Bước 3: kiểm tệp và nội dung.",
       "Model card đủ 7 mục và YAML hợp lệ (5 điểm). Lưu đủ tệp (3 điểm). Bảng kết quả và đoạn mã dùng (2 điểm).",
       r'''import os
import tempfile
import yaml
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import BertConfig, BertForSequenceClassification, PreTrainedTokenizerFast

MUC = ["## Mô tả", "## Mục đích và giới hạn", "## Dữ liệu huấn luyện", "## Quy trình huấn luyện", "## Kết quả", "## Thiên lệch và rủi ro", "## Cách dùng"]


def tao_model_card(tt):
    meta = yaml.safe_dump({"language": tt["language"], "license": tt["license"], "tags": tt["tags"], "metrics": list(tt["ket_qua"])}, allow_unicode=True)
    bang = "| Chỉ số | Giá trị |\n| --- | --- |\n" + "\n".join(f"| {k} | {v} |" for k, v in tt["ket_qua"].items())
    sieu = "\n".join(f"- {k}: {v}" for k, v in tt["sieu_tham_so"].items())
    return (f"---\n{meta}---\n# {tt['ten']}\n\n## Mô tả\n{tt['mo_ta']}\n\n## Mục đích và giới hạn\n{tt['gioi_han']}\n\n## Dữ liệu huấn luyện\n{tt['du_lieu']}\n\n"
            f"## Quy trình huấn luyện\n{sieu}\n\n## Kết quả\n{bang}\n\n## Thiên lệch và rủi ro\n{tt['rui_ro']}\n\n## Cách dùng\n```python\n{tt['cach_dung']}\n```\n")


if __name__ == "__main__":
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(["đội rồng làm demo", "ban giám khảo chấm"], trainers.BpeTrainer(vocab_size=60, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    model = BertForSequenceClassification(BertConfig(vocab_size=tokenizer.vocab_size, hidden_size=32, num_hidden_layers=1, num_attention_heads=2, intermediate_size=64, max_position_embeddings=32, num_labels=2))
    d = tempfile.mkdtemp(); model.save_pretrained(d); tokenizer.save_pretrained(d)
    tt = {"ten": "phan-loai-phan-hoi-demo", "language": "vi", "license": "mit", "tags": ["text-classification", "demo"], "ket_qua": {"accuracy": 0.93, "f1": 0.92},
          "mo_ta": "Mô hình BERT nhỏ phân loại phản hồi tích cực hoặc tiêu cực, huấn luyện trên dữ liệu tổng hợp.",
          "gioi_han": "Chỉ để minh hoạ quy trình; dữ liệu tổng hợp không đại diện tiếng Việt thật; không dùng cho quyết định ảnh hưởng tới người.",
          "du_lieu": "400 câu sinh tự động từ danh sách từ khoá, chia 75/25.", "sieu_tham_so": {"learning_rate": "5e-4", "epochs": 3, "batch_size": 16},
          "rui_ro": "Mô hình học từ khoá nên dễ bị đánh lừa bằng câu phủ định.", "cach_dung": "from transformers import pipeline\nclf = pipeline('text-classification', model='<đường dẫn>')\nclf('app chạy mượt')"}
    with open(os.path.join(d, "README.md"), "w", encoding="utf-8") as f:
        f.write(tao_model_card(tt))
    tep = set(os.listdir(d))
    assert "config.json" in tep and ("model.safetensors" in tep or "pytorch_model.bin" in tep) and "tokenizer.json" in tep and "README.md" in tep, tep
    md = open(os.path.join(d, "README.md"), encoding="utf-8").read(); meta = yaml.safe_load(md.split("---")[1])
    assert all(m in md for m in MUC) and meta["language"] == "vi" and "| accuracy | 0.93 |" in md and "```python" in md
    print(sorted(tep)); print("OK")
'''),
    ],
    ["Scheduler tuyến tính với warm-up làm gì với learning rate?",
     "Đường cong học thế nào là overfit?",
     "Model card cần những mục nào?"]),

lesson("K7", 8, "Agents Course Unit 1, phần 1: agent, LLM, thông điệp và công cụ", 4,
    "Định nghĩa agent (LLM lập luận và hành động qua công cụ), ôn LLM dưới góc nhìn agent, định dạng thông điệp và chat template, và mô tả công cụ để LLM gọi được.",
    ["Agent = LLM (bộ não) + công cụ (tay chân) + vòng lặp",
     "Thông điệp system, user, assistant và chat template",
     "Token đặc biệt đánh dấu lượt và kết thúc",
     "Công cụ được mô tả bằng tên, mô tả, tham số có kiểu",
     "LLM không chạy công cụ, nó chỉ sinh lời gọi dạng văn bản"],
    ag("unit1/introduction", "Unit 1 Introduction to Agents, mục 1 đến 7", "Các mục Introduction; What is an Agent?; Quick Quiz 1; What are LLMs?; Messages and Special Tokens; What are Tools?; Quick Quiz 2.",
       "Phần đọc không cần tài khoản; quiz chấm trên trang.", requires_account=False),
    [fr("Hugging Face docs: Chat Templates", "https://huggingface.co/docs/transformers/chat_templating", "Mục Applying chat templates và Writing your own",
        "Cách tokenizer biến list thông điệp thành chuỗi có token đặc biệt; dùng trong bài tập.")],
    [("Agents Course Unit 1, Quick Quiz 1 và 2", AG + "unit1/quiz1", "Hai quiz chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Unit 1, agent khác chatbot thường ở điểm nào? (b) Vì sao thông điệp system quan trọng với agent? (c) Khi LLM sinh ra chuỗi mô tả lời gọi công cụ, ai thực thi công cụ và kết quả quay về LLM bằng cách nào? (d) Viết mô tả công cụ tra_thoi_khoa_bieu(ma_lop: str, ngay: str) theo định dạng tên, mô tả, tham số, kiểu, kết quả trả về.",
       "LLM chỉ sinh văn bản; phần mã của agent phân tích văn bản đó, gọi hàm, rồi đưa kết quả vào thông điệp tiếp theo.",
       "(a) Agent có khả năng hành động qua công cụ và lặp quan sát, không chỉ trả lời. (b) Nó đặt vai trò, liệt kê công cụ và định dạng lời gọi mà LLM phải tuân theo. (c) Mã của agent (runtime) phân tích chuỗi, gọi hàm Python thật, rồi chèn kết quả vào ngữ cảnh dưới dạng thông điệp quan sát. (d) Tên: tra_thoi_khoa_bieu; mô tả: trả về các môn học của lớp trong một ngày; tham số: ma_lop (str, ví dụ 71CSQT), ngay (str, yyyy-mm-dd); trả về: list dict gồm tên môn, giờ, phòng.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Viết hàm mo_ta_cong_cu(ham) dùng inspect và type hints để sinh tự động mô tả công cụ dạng JSON schema (name, description từ docstring, parameters với type và required) cho ba hàm Python bạn tự viết (máy tính, tra thời khoá biểu, đổi đơn vị). Kiểm: schema đúng kiểu cho int, float, str, bool; tham số có mặc định không nằm trong required; json.dumps được.",
       "inspect.signature(ham).parameters cho tên, annotation, default. Ánh xạ kiểu Python sang JSON: int→integer, float→number, str→string, bool→boolean.",
       "Bước 1: bảng ánh xạ kiểu. Bước 2: hàm sinh schema. Bước 3: ba hàm mẫu. Bước 4: kiểm.",
       "Sinh schema từ chữ ký đúng (5 điểm). required đúng (2 điểm). Ba công cụ và kiểm JSON (3 điểm).",
       r'''import inspect
import json

KIEU = {int: "integer", float: "number", str: "string", bool: "boolean"}


def mo_ta_cong_cu(ham):
    sig = inspect.signature(ham); props, required = {}, []
    for ten, p in sig.parameters.items():
        props[ten] = {"type": KIEU[p.annotation]}
        if p.default is inspect.Parameter.empty:
            required.append(ten)
        else:
            props[ten]["default"] = p.default
    return {"name": ham.__name__, "description": (ham.__doc__ or "").strip(), "parameters": {"type": "object", "properties": props, "required": required}}


def may_tinh(bieu_thuc: str) -> float:
    """Tính giá trị một biểu thức số học gồm + - * / và ngoặc."""
    return float(eval(bieu_thuc, {"__builtins__": {}}, {}))


def tra_thoi_khoa_bieu(ma_lop: str, ngay: str, chi_tiet: bool = False) -> list:
    """Trả về các môn học của một lớp trong một ngày dạng yyyy-mm-dd."""
    return [{"mon": "Giải tích 1", "gio": "07:00", "phong": "H1-301"}] if ma_lop == "71CSQT" else []


def doi_don_vi(gia_tri: float, tu: str, sang: str, lam_tron: int = 2) -> float:
    """Đổi độ dài giữa m, km, cm."""
    he_so = {"m": 1.0, "km": 1000.0, "cm": 0.01}; return round(gia_tri * he_so[tu] / he_so[sang], lam_tron)


if __name__ == "__main__":
    s = [mo_ta_cong_cu(f) for f in (may_tinh, tra_thoi_khoa_bieu, doi_don_vi)]
    assert s[0]["parameters"]["properties"]["bieu_thuc"]["type"] == "string" and s[0]["parameters"]["required"] == ["bieu_thuc"]
    assert s[1]["parameters"]["properties"]["chi_tiet"] == {"type": "boolean", "default": False} and s[1]["parameters"]["required"] == ["ma_lop", "ngay"]
    assert s[2]["parameters"]["properties"]["gia_tri"]["type"] == "number" and s[2]["parameters"]["properties"]["lam_tron"]["type"] == "integer"
    assert s[1]["description"].startswith("Trả về các môn học")
    print(json.dumps(s[2], ensure_ascii=False)); print("OK")
'''),
    ex("mo_rong", "code",
       "Viết chat template Jinja riêng cho tokenizer nhanh của bạn (bài 4) theo kiểu ChatML: mỗi thông điệp bọc bởi <|im_start|>role\\n...<|im_end|>, thêm <|im_start|>assistant\\n khi add_generation_prompt=True; đăng ký các token đặc biệt; kiểm apply_chat_template với list thông điệp system, user, assistant cho đúng chuỗi mong đợi; kiểm token đặc biệt được mã hoá thành một id duy nhất; so sánh số token khi có và không có thông điệp system dài.",
       "tokenizer.chat_template = chuỗi Jinja; tokenizer.add_special_tokens({\"additional_special_tokens\": [...]}). apply_chat_template(messages, tokenize=False).",
       "Bước 1: tokenizer với token đặc biệt. Bước 2: template Jinja. Bước 3: ba kiểm tra.",
       "Template Jinja đúng ChatML (4 điểm). Token đặc biệt thành một id (3 điểm). So sánh chi phí system prompt (3 điểm).",
       r'''from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import PreTrainedTokenizerFast

TEMPLATE = ("{% for m in messages %}<|im_start|>{{ m['role'] }}\n{{ m['content'] }}<|im_end|>\n{% endfor %}"
            "{% if add_generation_prompt %}<|im_start|>assistant\n{% endif %}")

if __name__ == "__main__":
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(["bạn là trợ lý của đội rồng", "xin chào tôi cần tra lịch học hôm nay", "lớp 71CSQT học giải tích lúc 7 giờ"], trainers.BpeTrainer(vocab_size=200, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    tokenizer.add_special_tokens({"additional_special_tokens": ["<|im_start|>", "<|im_end|>"]}); tokenizer.chat_template = TEMPLATE
    msgs = [{"role": "system", "content": "bạn là trợ lý của đội rồng"}, {"role": "user", "content": "tra lịch học hôm nay"}, {"role": "assistant", "content": "lớp 71CSQT học giải tích lúc 7 giờ"}]
    chuoi = tokenizer.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    mong = ("<|im_start|>system\nbạn là trợ lý của đội rồng<|im_end|>\n<|im_start|>user\ntra lịch học hôm nay<|im_end|>\n"
            "<|im_start|>assistant\nlớp 71CSQT học giải tích lúc 7 giờ<|im_end|>\n<|im_start|>assistant\n")
    assert chuoi == mong, chuoi
    ids = tokenizer("<|im_start|>")["input_ids"]; assert len(ids) == 1 and ids[0] == tokenizer.convert_tokens_to_ids("<|im_start|>")
    ngan = tokenizer.apply_chat_template(msgs[1:], tokenize=True, add_generation_prompt=True)
    dai = tokenizer.apply_chat_template([{"role": "system", "content": "bạn là trợ lý của đội rồng " * 20}] + msgs[1:], tokenize=True, add_generation_prompt=True)
    n_ngan = len(ngan["input_ids"]) if isinstance(ngan, dict) or hasattr(ngan, "keys") else len(ngan)
    n_dai = len(dai["input_ids"]) if isinstance(dai, dict) or hasattr(dai, "keys") else len(dai)
    print(f"token: không system {n_ngan}, system dài {n_dai}")
    assert n_dai > n_ngan + 50
    print("OK")
'''),
    ],
    ["Agent gồm những thành phần nào?",
     "Ai thực thi công cụ khi LLM sinh lời gọi?",
     "Chat template làm gì với list thông điệp?"]),

lesson("K7", 9, "Agents Course Unit 1, phần 2: vòng Thought, Action, Observation và agent đầu tiên", 4,
    "Cài vòng lặp ReAct: LLM suy nghĩ, sinh hành động dạng JSON, mã thực thi công cụ, quan sát quay lại ngữ cảnh; dựng agent tối giản không phụ thuộc thư viện rồi so với smolagents.",
    ["Chu trình Thought, Action, Observation lặp đến khi có câu trả lời",
     "Hành động dạng JSON hoặc mã để phân tích được",
     "Dừng sinh sau Action để chờ quan sát (stop sequence)",
     "Dummy agent library: tự viết vòng lặp vài chục dòng",
     "Giới hạn số bước và xử lý lỗi công cụ"],
    ag("unit1/agent-steps-and-structure", "Unit 1 Introduction to Agents, mục 8 đến 15", "Các mục Understanding AI Agents through the Thought-Action-Observation Cycle; Thought, Internal Reasoning and the Re-Act Approach; Actions; Observe; Dummy Agent Library; Let's Create Our First Agent Using smolagents; Unit 1 Final Quiz; Conclusion.",
       "Mục tạo agent đầu tiên cần tài khoản Hugging Face để tạo Space và gọi Inference API."),
    [fr("smolagents docs: Guided tour", "https://huggingface.co/docs/smolagents/guided_tour", "Mục CodeAgent và ToolCallingAgent",
        "Thư viện mà Unit 1 dùng ở mục tutorial; bài 10 học kỹ.")],
    [("Agents Course Unit 1, Final Quiz", AG + "unit1/final-quiz", "Quiz chấm trên trang, cần đăng nhập để nhận chứng chỉ")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Viết tay một vết chạy ReAct cho câu hỏi: \"Lớp 71CSQT ngày mai học môn gì lúc 7 giờ và phòng đó cách cổng bao xa?\" với hai công cụ tra_thoi_khoa_bieu và khoang_cach_phong. Ghi đủ Thought, Action (JSON), Observation cho từng bước và Final Answer. Sau đó chỉ ra bước nào sẽ hỏng nếu LLM quên stop sequence sau Action.",
       "Mỗi vòng chỉ một hành động. Không có stop sequence, LLM sẽ tự bịa Observation thay vì chờ công cụ.",
       "Thought 1: cần biết ngày mai và môn 7 giờ. Action 1: {\"tool\": \"tra_thoi_khoa_bieu\", \"args\": {\"ma_lop\": \"71CSQT\", \"ngay\": \"2027-01-05\"}}. Observation 1: Giải tích 1, 07:00, H1-301. Thought 2: cần khoảng cách phòng H1-301. Action 2: {\"tool\": \"khoang_cach_phong\", \"args\": {\"phong\": \"H1-301\"}}. Observation 2: 250 m. Final Answer: Giải tích 1 ở H1-301, cách cổng 250 m. Không có stop sequence: sau Action 1, LLM tự viết Observation 1 bịa (ví dụ Vật lý 1) và lập luận tiếp trên dữ liệu sai.",
       "Vết chạy đủ hai vòng đúng định dạng (7 điểm). Chỉ ra lỗi thiếu stop sequence (3 điểm)."),
    ex("van_dung", "code",
       "Viết agent ReAct tối giản không dùng thư viện: hàm chay_agent(cau_hoi, llm, cong_cu, max_buoc) với llm là một hàm nhận chuỗi prompt và trả văn bản; mỗi bước agent nối prompt, gọi llm, tìm khối Action JSON bằng regex, thực thi công cụ, nối Observation; dừng khi thấy Final Answer hoặc quá max_buoc. Dùng một LLM giả theo luật (hàm Python xem prompt và trả Thought/Action phù hợp) để kiểm: câu hỏi hai bước trả lời đúng; công cụ không tồn tại cho Observation lỗi rõ và agent vẫn tiếp tục; vượt max_buoc trả về thông báo dừng.",
       "LLM giả: nếu chưa có Observation nào thì gọi công cụ 1; nếu có một Observation thì gọi công cụ 2; sau đó trả Final Answer từ các Observation.",
       "Bước 1: công cụ dict tên → hàm. Bước 2: vòng lặp với regex r'Action:\\s*(\\{.*?\\})'. Bước 3: LLM giả. Bước 4: ba ca kiểm.",
       "Vòng lặp ReAct đúng với phân tích JSON (5 điểm). Xử lý công cụ lỗi và max_buoc (3 điểm). LLM giả và kiểm (2 điểm).",
       r'''import json
import re

CONG_CU = {
    "tra_thoi_khoa_bieu": lambda ma_lop, ngay: {"mon": "Giải tích 1", "gio": "07:00", "phong": "H1-301"} if ma_lop == "71CSQT" else {},
    "khoang_cach_phong": lambda phong: {"H1-301": 250, "H2-105": 400}.get(phong, "không có dữ liệu"),
}
MAU_ACTION = re.compile(r"Action:\s*(\{.*?\})\s*$", re.S | re.M)


def chay_agent(cau_hoi, llm, cong_cu, max_buoc=5):
    prompt = f"Câu hỏi: {cau_hoi}\n"; vet = []
    for _ in range(max_buoc):
        ra = llm(prompt); prompt += ra + "\n"; vet.append(ra)
        if "Final Answer:" in ra:
            return ra.split("Final Answer:", 1)[1].strip(), vet
        m = MAU_ACTION.search(ra)
        if not m:
            obs = "Lỗi: không tìm thấy Action hợp lệ"
        else:
            try:
                a = json.loads(m.group(1)); obs = str(cong_cu[a["tool"]](**a["args"])) if a["tool"] in cong_cu else f"Lỗi: công cụ {a['tool']} không tồn tại"
            except Exception as e:
                obs = f"Lỗi khi chạy công cụ: {e}"
        prompt += f"Observation: {obs}\n"
    return "Dừng: quá số bước cho phép", vet


def llm_gia(prompt):
    obs = re.findall(r"Observation: (.*)", prompt)
    if "lỗi" in prompt.split("\n")[0].lower() and not obs:
        return 'Thought: thử công cụ lạ.\nAction: {"tool": "khong_co", "args": {}}'
    if not obs:
        return 'Thought: cần thời khoá biểu.\nAction: {"tool": "tra_thoi_khoa_bieu", "args": {"ma_lop": "71CSQT", "ngay": "2027-01-05"}}'
    if len(obs) == 1 and obs[0].startswith("Lỗi"):
        return 'Thought: công cụ lạ không có, dùng công cụ đúng.\nAction: {"tool": "tra_thoi_khoa_bieu", "args": {"ma_lop": "71CSQT", "ngay": "2027-01-05"}}'
    if not any("250" in o or "400" in o for o in obs):
        phong = re.search(r"'phong': '([^']+)'", obs[-1]).group(1)
        return f'Thought: cần khoảng cách.\nAction: {{"tool": "khoang_cach_phong", "args": {{"phong": "{phong}"}}}}'
    return f"Thought: đủ dữ liệu.\nFinal Answer: Giải tích 1 ở H1-301, cách cổng {obs[-1]} m."


if __name__ == "__main__":
    tra_loi, vet = chay_agent("Lớp 71CSQT ngày mai học gì lúc 7 giờ và phòng cách cổng bao xa?", llm_gia, CONG_CU)
    assert tra_loi == "Giải tích 1 ở H1-301, cách cổng 250 m." and len(vet) == 3, (tra_loi, vet)
    tra_loi2, vet2 = chay_agent("(lỗi) câu hỏi có công cụ lạ", llm_gia, CONG_CU)
    assert tra_loi2.startswith("Giải tích 1") and len(vet2) == 4
    lap = lambda p: 'Thought: lặp.\nAction: {"tool": "khoang_cach_phong", "args": {"phong": "H1-301"}}'
    assert chay_agent("x", lap, CONG_CU, max_buoc=3)[0].startswith("Dừng")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Thay LLM giả bằng mô hình ngôn ngữ ký tự thật đã huấn luyện (GPT2 nhỏ của bài 1) để thấy vì sao mô hình nhỏ không làm agent được: huấn luyện nó trên 50 vết ReAct mẫu tự sinh (định dạng cố định), rồi cho sinh với stop sequence tại \"Observation:\"; đo tỉ lệ bước có Action JSON phân tích được trên 20 câu hỏi mới. Báo tỉ lệ và nhận xét; kiểm stop sequence hoạt động (chuỗi sinh không chứa Observation do mô hình tự bịa).",
       "Stop sequence: dừng sinh khi chuỗi vừa sinh kết thúc bằng 'Observation:'; cắt bỏ phần đó. Tỉ lệ thấp là kết quả hợp lý; đừng ép.",
       "Bước 1: sinh 50 vết mẫu với hai lớp và hai ngày khác nhau. Bước 2: huấn luyện GPT2 ký tự 300 bước. Bước 3: hàm sinh có stop sequence. Bước 4: đo tỉ lệ JSON hợp lệ, in nhận xét.",
       "Dữ liệu vết và huấn luyện (3 điểm). Stop sequence đúng (4 điểm). Đo và nhận xét trung thực (3 điểm).",
       r'''import json
import re
import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(10); torch.set_num_threads(2)
LOP = ["71CSQT", "72CSQT", "70XD1"]; NGAY = ["2027-01-05", "2027-01-06", "2027-01-07"]


def vet(lop, ngay):
    return (f"Câu hỏi: Lớp {lop} ngày {ngay} học gì?\nThought: cần thời khoá biểu.\n"
            f'Action: {{"tool": "tra_thoi_khoa_bieu", "args": {{"ma_lop": "{lop}", "ngay": "{ngay}"}}}}\nObservation:')


if __name__ == "__main__":
    kho = "\n".join(vet(l, n) for l in LOP for n in NGAY for _ in range(6)) + "\n"
    chars = sorted(set(kho) | set("0123456789")); idx = {c: i for i, c in enumerate(chars)}; V = len(chars); L = 96; data = torch.tensor([idx[c] for c in kho])
    m = GPT2LMHeadModel(GPT2Config(vocab_size=V, n_positions=256, n_embd=96, n_layer=2, n_head=4, bos_token_id=0, eos_token_id=0)); opt = torch.optim.AdamW(m.parameters(), lr=0.003); gen = torch.Generator().manual_seed(10)
    for _ in range(300):
        s = torch.randint(0, len(data) - L - 1, (32,), generator=gen); x = torch.stack([data[i:i + L] for i in s])
        opt.zero_grad(); m(x, labels=x).loss.backward(); opt.step()
    m.eval()

    def sinh_den_stop(moi, stop="Observation:", toi_da=160):
        x = torch.tensor([[idx[c] for c in moi]]); ra = moi
        for _ in range(toi_da):
            with torch.no_grad():
                c = m(x[:, -200:]).logits[0, -1].argmax()
            ra += chars[c]; x = torch.cat([x, c.view(1, 1)], 1)
            if ra.endswith(stop):
                return ra[:-len(stop)]
        return ra

    hop_le = 0; cau_hoi = [f"Câu hỏi: Lớp {l} ngày {n} học gì?\n" for l in ["73CSQT", "71CSQT"] for n in ["2027-02-01", "2027-01-06", "2027-03-09", "2027-01-05", "2027-01-07"]] * 2
    for q in cau_hoi:
        ra = sinh_den_stop(q); assert "Observation:" not in ra
        mm = re.search(r"Action:\s*(\{.*\})", ra)
        try:
            a = json.loads(mm.group(1)) if mm else None; hop_le += bool(a and a.get("tool") == "tra_thoi_khoa_bieu" and set(a.get("args", {})) == {"ma_lop", "ngay"})
        except json.JSONDecodeError:
            pass
    print(f"Action JSON hợp lệ: {hop_le}/{len(cau_hoi)}; mô hình ký tự nhỏ chỉ chép mẫu, lớp hay ngày lạ dễ sai, nên agent thật cần LLM lớn hoặc tinh chỉnh có chủ đích")
    print("OK")
'''),
    ],
    ["Một vòng ReAct gồm ba phần nào?",
     "Stop sequence đặt ở đâu và để làm gì?",
     "Agent tối giản cần xử lý những lỗi nào?"]),

lesson("K7", 10, "Agents Course Unit 2.1: smolagents", 4.5,
    "Dùng framework smolagents: CodeAgent sinh mã Python để hành động, ToolCallingAgent sinh JSON, định nghĩa công cụ bằng decorator, bảo vệ khi chạy mã do LLM sinh, và theo dõi vết chạy.",
    ["CodeAgent hành động bằng mã Python, gọn hơn JSON nhiều bước",
     "Công cụ khai báo bằng @tool với docstring có kiểu",
     "Thực thi mã cần sandbox và danh sách import cho phép",
     "ToolCallingAgent hợp khi mô hình giỏi JSON",
     "Theo dõi vết bằng log từng bước"],
    ag("unit2/smolagents/introduction", "Unit 2.1 The smolagents framework", "Toàn bộ unit 2.1: giới thiệu, CodeAgent, ToolCallingAgent, Tools, Retrieval agents, Multi-agent, Vision agents (đọc lướt hai mục cuối)."),
    [fr("smolagents docs: Secure code execution", "https://huggingface.co/docs/smolagents/tutorials/secure_code_execution", "Toàn bộ trang",
        "Vì sao và cách chạy mã của agent trong môi trường cách ly.")],
    [("Agents Course Unit 2.1", AG + "unit2/smolagents/introduction", "Các notebook của unit chạy trên Colab với Inference API, cần tài khoản")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Unit 2.1 nêu lợi thế của hành động bằng mã so với JSON; nêu hai lợi thế và một rủi ro. (b) Vì sao docstring của công cụ phải mô tả cả kiểu và ý nghĩa từng tham số? (c) Danh sách import cho phép (authorized imports) bảo vệ khỏi điều gì? (d) Khi nào chọn ToolCallingAgent thay vì CodeAgent?",
       "Mã cho phép ghép nhiều lời gọi, vòng lặp và biến trung gian trong một bước. Rủi ro: thực thi mã tuỳ ý.",
       "(a) Lợi thế: một bước làm được nhiều lời gọi và xử lý trung gian; mã là định dạng LLM đã thấy nhiều nên ít lỗi cú pháp. Rủi ro: mã do LLM sinh có thể xoá tệp, gọi mạng, chạy vô hạn. (b) LLM chỉ biết công cụ qua mô tả; thiếu kiểu và ý nghĩa thì gọi sai. (c) Mã gọi os, subprocess, requests ngoài ý muốn. (d) Khi mô hình nhỏ hoặc API chỉ hỗ trợ gọi hàm JSON, hoặc môi trường không cho phép thực thi mã.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Không cần Inference API: tự viết một CodeAgent tối giản để hiểu cơ chế: agent nhận mã Python do LLM giả sinh, kiểm tra tĩnh bằng ast (chỉ cho phép gọi các công cụ đã đăng ký và các hàm an toàn như len, sum, round; cấm import, cấm thuộc tính bắt đầu bằng gạch dưới, cấm exec và eval), rồi chạy bằng exec với namespace chỉ chứa công cụ và biến final_answer. Kiểm: mã hợp lệ chạy và trả kết quả; mã có import os bị từ chối; mã gọi hàm lạ bị từ chối; mã truy cập __class__ bị từ chối.",
       "ast.walk để duyệt; ast.Import và ast.ImportFrom cấm; ast.Call với func là ast.Name kiểm tên trong danh sách; ast.Attribute kiểm attr không bắt đầu bằng '_'.",
       "Bước 1: kiem_ma(ma, ten_cho_phep) trả về (ok, lý do). Bước 2: chay_ma với namespace giới hạn và builtins rỗng cộng vài hàm an toàn. Bước 3: bốn ca kiểm.",
       "Kiểm tĩnh bằng ast đủ bốn luật (5 điểm). Thực thi với namespace giới hạn (3 điểm). Bốn ca kiểm (2 điểm).",
       r'''import ast

AN_TOAN = {"len", "sum", "round", "min", "max", "sorted", "str", "int", "float", "range", "final_answer"}


def kiem_ma(ma, ten_cho_phep):
    try:
        cay = ast.parse(ma)
    except SyntaxError as e:
        return False, f"lỗi cú pháp: {e.msg}"
    cho_phep = set(ten_cho_phep) | AN_TOAN
    for nut in ast.walk(cay):
        if isinstance(nut, (ast.Import, ast.ImportFrom)):
            return False, "cấm import"
        if isinstance(nut, ast.Attribute) and nut.attr.startswith("_"):
            return False, f"cấm thuộc tính {nut.attr}"
        if isinstance(nut, ast.Call):
            if isinstance(nut.func, ast.Name) and nut.func.id not in cho_phep:
                return False, f"hàm không được phép: {nut.func.id}"
            if isinstance(nut.func, ast.Attribute) and nut.func.attr in ("eval", "exec", "system", "open"):
                return False, f"cấm gọi {nut.func.attr}"
    return True, "ok"


def chay_ma(ma, cong_cu):
    ok, ly_do = kiem_ma(ma, cong_cu)
    if not ok:
        return {"loi": ly_do}
    kq = {}
    ns = {"__builtins__": {k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k) for k in AN_TOAN - {"final_answer"}}, **cong_cu, "final_answer": lambda x: kq.setdefault("ket_qua", x)}
    exec(compile(ma, "<agent>", "exec"), ns)
    return kq


if __name__ == "__main__":
    cong_cu = {"tra_thoi_khoa_bieu": lambda ma_lop, ngay: [{"mon": "Giải tích 1", "gio": "07:00"}, {"mon": "Vật lý 1", "gio": "09:00"}],
               "khoang_cach_phong": lambda phong: 250}
    tot = 'mon = tra_thoi_khoa_bieu("71CSQT", "2027-01-05")\nsang = [m["mon"] for m in mon if m["gio"] < "08:00"]\nfinal_answer(", ".join(sang) + f" cách cổng {khoang_cach_phong(\'H1-301\')} m")'
    assert chay_ma(tot, cong_cu) == {"ket_qua": "Giải tích 1 cách cổng 250 m"}
    assert chay_ma("import os\nfinal_answer(os.listdir('.'))", cong_cu)["loi"] == "cấm import"
    assert "không được phép" in chay_ma("final_answer(open('x').read())", cong_cu)["loi"]
    assert "cấm thuộc tính" in chay_ma("final_answer(().__class__)", cong_cu)["loi"]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Thêm vào CodeAgent tối giản: giới hạn thời gian chạy mỗi đoạn mã (signal.alarm trên Linux hoặc chạy trong thread có timeout), giới hạn số bước, và log vết từng bước dạng list dict {buoc, ma, ket_qua_hoac_loi, thoi_gian}. Viết LLM giả sinh mã theo kịch bản gồm một bước lỗi (gọi công cụ với tham số sai kiểu) rồi bước sửa; kiểm vết có đúng 2 bước, bước 1 ghi lỗi, bước 2 có kết quả; kiểm vòng lặp vô hạn bị cắt bởi timeout.",
       "Dùng threading với join(timeout) và cờ; hoặc signal.SIGALRM nếu trên Linux. Vòng vô hạn: while True: pass.",
       "Bước 1: hàm chay_co_timeout. Bước 2: vòng agent ghi vết. Bước 3: LLM giả hai bước. Bước 4: kiểm.",
       "Timeout hoạt động (4 điểm). Vết đủ trường (3 điểm). Kịch bản lỗi rồi sửa (3 điểm).",
       r'''import ast
import signal
import time

AN_TOAN = {"len", "sum", "round", "str", "int", "final_answer"}


def kiem_ma(ma, cho_phep):
    cay = ast.parse(ma)
    for nut in ast.walk(cay):
        if isinstance(nut, (ast.Import, ast.ImportFrom)) or (isinstance(nut, ast.Attribute) and nut.attr.startswith("_")):
            raise ValueError("mã bị cấm")
        if isinstance(nut, ast.Call) and isinstance(nut.func, ast.Name) and nut.func.id not in cho_phep | AN_TOAN:
            raise ValueError(f"hàm không được phép: {nut.func.id}")


def chay_co_timeout(ma, cong_cu, giay=1):
    kiem_ma(ma, set(cong_cu)); kq = {}
    ns = {"__builtins__": {"len": len, "sum": sum, "round": round, "str": str, "int": int}, **cong_cu, "final_answer": lambda x: kq.setdefault("ket_qua", x)}

    def het_gio(signum, frame):
        raise TimeoutError("quá thời gian")
    cu = signal.signal(signal.SIGALRM, het_gio); signal.alarm(giay)
    try:
        exec(compile(ma, "<agent>", "exec"), ns)
    finally:
        signal.alarm(0); signal.signal(signal.SIGALRM, cu)
    return kq.get("ket_qua")


def chay_agent(llm, cong_cu, max_buoc=4):
    vet = []
    for b in range(1, max_buoc + 1):
        ma = llm(vet); t = time.perf_counter()
        try:
            kq = chay_co_timeout(ma, cong_cu); vet.append({"buoc": b, "ma": ma, "ket_qua": kq, "thoi_gian": time.perf_counter() - t})
            if kq is not None:
                return kq, vet
        except Exception as e:
            vet.append({"buoc": b, "ma": ma, "loi": f"{type(e).__name__}: {e}", "thoi_gian": time.perf_counter() - t})
    return None, vet


def llm_gia(vet):
    if not vet:
        return 'final_answer(khoang_cach_phong(301))'            # sai kiểu: công cụ cần chuỗi
    return 'final_answer(khoang_cach_phong("H1-301"))'


if __name__ == "__main__":
    cong_cu = {"khoang_cach_phong": lambda phong: {"H1-301": 250}[phong.upper()]}
    kq, vet = chay_agent(llm_gia, cong_cu)
    assert kq == 250 and len(vet) == 2 and "loi" in vet[0] and vet[1]["ket_qua"] == 250, vet
    t = time.perf_counter(); kq2, vet2 = chay_agent(lambda v: "while True:\n    pass", cong_cu, max_buoc=1)
    assert kq2 is None and "TimeoutError" in vet2[0]["loi"] and time.perf_counter() - t < 3
    print([{k: v for k, v in b.items() if k != "ma"} for b in vet]); print("OK")
'''),
    ],
    ["CodeAgent hành động bằng gì và vì sao?",
     "Thực thi mã của agent cần bảo vệ những gì?",
     "Khi nào dùng ToolCallingAgent?"]),
]
