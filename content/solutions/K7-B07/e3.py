import os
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
