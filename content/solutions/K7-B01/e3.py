import time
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
