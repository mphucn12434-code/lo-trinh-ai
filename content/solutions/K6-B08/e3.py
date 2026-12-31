import warnings
import numpy as np
import torch
from sklearn.exceptions import ConvergenceWarning
from sklearn.neural_network import MLPClassifier
from torch import nn

warnings.filterwarnings("ignore", category=ConvergenceWarning); torch.manual_seed(15); torch.set_num_threads(2)


def sinh(rng, n):
    n_hiem = int(0.05 * n); n_pho = n - n_hiem
    X = np.vstack([rng.normal([2, 2], 0.6, (n_pho, 2)), rng.normal([-3, -1], 0.4, (n_hiem, 2)), rng.normal([-1, -1], 0.9, (n, 2))])
    return X, np.r_[np.ones(n), np.zeros(n)], np.r_[np.zeros(n_pho), np.ones(n_hiem), np.full(n, 2)]


class VAE(nn.Module):
    def __init__(self):
        super().__init__(); self.enc = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 4)); self.dec = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 2))

    def forward(self, x):
        mu, logvar = self.enc(x).chunk(2, 1); z = mu + torch.exp(0.5 * logvar) * torch.randn_like(mu); return self.dec(z), mu, logvar


if __name__ == "__main__":
    rng = np.random.default_rng(15); Xtr, ytr, ctr = sinh(rng, 2000); Xte, yte, cte = sinh(rng, 2000)
    Xs = (Xtr - Xtr.mean(0)) / Xtr.std(0); Xt = torch.tensor(Xs, dtype=torch.float32)
    vae = VAE(); opt = torch.optim.Adam(vae.parameters(), lr=0.005)
    for _ in range(800):
        xh, mu, lv = vae(Xt); kl = 0.5 * (mu ** 2 + lv.exp() - 1 - lv).sum(1).mean()
        opt.zero_grad(); (((xh - Xt) ** 2).sum(1).mean() + kl).backward(); opt.step()
    with torch.no_grad():
        mu = vae.enc(Xt).chunk(2, 1)[0].numpy()
    H, xe, ye = np.histogram2d(mu[:, 0], mu[:, 1], bins=12)
    ix = np.clip(np.digitize(mu[:, 0], xe) - 1, 0, 11); iy = np.clip(np.digitize(mu[:, 1], ye) - 1, 0, 11); mat_do = H[ix, iy]
    assert mat_do[ctr == 1].mean() < mat_do[ctr == 0].mean() / 2, (mat_do[ctr == 1].mean(), mat_do[ctr == 0].mean())
    rec = lambda m: float(np.mean(m.predict(Xte)[cte == 1] == 1))
    m0 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr, ytr)
    w = 1 / (mat_do + 1); w /= w.sum(); chon = rng.choice(len(Xtr), len(Xtr), p=w)
    m1 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr[chon], ytr[chon])
    print(f"mật độ ẩn: cụm hiếm {mat_do[ctr == 1].mean():.1f}, cụm phổ biến {mat_do[ctr == 0].mean():.1f}; recall cụm hiếm trước {rec(m0):.2f}, sau {rec(m1):.2f}")
    assert rec(m1) > rec(m0)
    print("OK")
