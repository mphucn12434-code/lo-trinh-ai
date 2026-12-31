import io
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
