import random
from collections import deque
import numpy as np
import torch
from torch import nn

torch.manual_seed(19); random.seed(19); torch.set_num_threads(2)


class Xe:
    def __init__(self, rng): self.rng = rng

    def reset(self):
        self.x = float(self.rng.uniform(-1, 1)); self.t = 0; return self.x

    def step(self, a):
        self.x += (0.1 if a == 1 else -0.1) + float(self.rng.normal(0, 0.02)); self.t += 1
        xong = abs(self.x) <= 0.05; return self.x, (1.0 if xong else -0.01), xong or self.t >= 50


def danh_gia(env, q, n=200):
    ok = 0
    for _ in range(n):
        s = env.reset(); xong = False
        while not xong:
            with torch.no_grad():
                a = int(q(torch.tensor([[s]])).argmax())
            s, r, xong = env.step(a)
        ok += r == 1.0
    return ok / n


if __name__ == "__main__":
    rng = np.random.default_rng(19); env = Xe(rng)
    q = nn.Sequential(nn.Linear(1, 32), nn.ReLU(), nn.Linear(32, 2)); q_dich = nn.Sequential(nn.Linear(1, 32), nn.ReLU(), nn.Linear(32, 2)); q_dich.load_state_dict(q.state_dict())
    opt = torch.optim.Adam(q.parameters(), lr=0.001); buf = deque(maxlen=5000); huber = nn.SmoothL1Loss(); buoc = 0; dat_tu = None; tot = (0.0, None)
    for ep in range(600):
        s = env.reset(); xong = False; eps = max(0.05, 1 - ep / 300)
        while not xong:
            a = random.randrange(2) if random.random() < eps else int(q(torch.tensor([[s]])).argmax())
            s2, r, xong = env.step(a); buf.append((s, a, r, s2, float(xong and r == 1.0))); s = s2; buoc += 1
            if len(buf) >= 500:
                b = random.sample(buf, 64); S, A, R, S2, D = (torch.tensor(x, dtype=torch.float32) for x in zip(*b))
                with torch.no_grad():
                    muc_tieu = R + 0.99 * q_dich(S2[:, None]).max(1).values * (1 - D)
                opt.zero_grad(); huber(q(S[:, None]).gather(1, A.long()[:, None]).squeeze(1), muc_tieu).backward(); opt.step()
            if buoc % 100 == 0:
                q_dich.load_state_dict(q.state_dict())
        if ep % 50 == 49:
            diem = danh_gia(env, q, 100)
            if diem > tot[0]:
                tot = (diem, {k: v.clone() for k, v in q.state_dict().items()})
            if dat_tu is None and diem >= 0.9:
                dat_tu = ep + 1
    cuoi = danh_gia(env, q); q.load_state_dict(tot[1]); tot_nhat = danh_gia(env, q)
    print(f"DQN: bản cuối {cuoi:.2f}, bản tốt nhất {tot_nhat:.2f}; đạt 0,9 từ tập {dat_tu} (REINFORCE bài 2 dùng 400 tập)")
    assert tot_nhat > 0.9
    print("OK")
