import tempfile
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
