import numpy as np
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
