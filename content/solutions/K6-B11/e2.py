import numpy as np
import torch
from torch import nn

torch.manual_seed(18); torch.set_num_threads(2)


class Xe:
    def __init__(self, rng): self.rng = rng

    def reset(self):
        self.x = float(self.rng.uniform(-1, 1)); self.t = 0; return self.x

    def step(self, a):
        self.x += (0.1 if a == 1 else -0.1) + float(self.rng.normal(0, 0.02)); self.t += 1
        xong = abs(self.x) <= 0.05; return self.x, (1.0 if xong else -0.01), xong or self.t >= 50


def chay(env, pi, tham_lam, gen=None):
    s = env.reset(); log_ps, rs = [], []; xong = False
    while not xong:
        logits = pi(torch.tensor([[s]], dtype=torch.float32))
        if tham_lam:
            a = int(logits.argmax())
        else:
            dist = torch.distributions.Categorical(logits=logits); a_t = dist.sample(); log_ps.append(dist.log_prob(a_t)); a = int(a_t)
        s, r, xong = env.step(a); rs.append(r)
    return log_ps, rs


def danh_gia(env, pi, n=200):
    return float(np.mean([chay(env, pi, True)[1][-1] == 1.0 for _ in range(n)]))


if __name__ == "__main__":
    rng = np.random.default_rng(18); env = Xe(rng)
    pi = nn.Sequential(nn.Linear(1, 16), nn.Tanh(), nn.Linear(16, 2)); opt = torch.optim.Adam(pi.parameters(), lr=0.02)
    truoc = danh_gia(env, pi); baseline = 0.0
    for ep in range(400):
        log_ps, rs = chay(env, pi, False)
        G = []; g = 0.0
        for r in reversed(rs):
            g = r + 0.99 * g; G.append(g)
        G = torch.tensor(G[::-1]); baseline = 0.9 * baseline + 0.1 * G[0].item()
        opt.zero_grad(); (-(torch.stack(log_ps).squeeze() * (G - baseline)).sum()).backward(); opt.step()
    sau = danh_gia(env, pi)
    print(f"tỉ lệ thành công: trước {truoc:.2f}, sau {sau:.2f}")
    assert sau > 0.9 and sau > truoc
    print("OK")
