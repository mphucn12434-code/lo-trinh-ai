import numpy as np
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
