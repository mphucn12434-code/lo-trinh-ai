import tempfile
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
