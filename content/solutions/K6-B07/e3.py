import numpy as np
import torch
from torch import nn

torch.manual_seed(13); torch.set_num_threads(2)


class VAE(nn.Module):
    def __init__(self):
        super().__init__(); self.enc = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 4)); self.dec = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 2))

    def forward(self, x):
        mu, logvar = self.enc(x).chunk(2, dim=1); z = mu + torch.exp(0.5 * logvar) * torch.randn_like(mu)
        return self.dec(z), mu, logvar


def huan_luyen(X, beta, buoc=1500):
    torch.manual_seed(13); m = VAE(); opt = torch.optim.Adam(m.parameters(), lr=0.005)
    for _ in range(buoc):
        xh, mu, logvar = m(X); kl = 0.5 * (mu ** 2 + logvar.exp() - 1 - logvar).sum(1).mean()
        opt.zero_grad(); (((xh - X) ** 2).sum(1).mean() + beta * kl).backward(); opt.step()
    return m


if __name__ == "__main__":
    rng = np.random.default_rng(13)
    X = torch.tensor(np.vstack([rng.normal([-2, 0], 0.4, (1000, 2)), rng.normal([2, 0], 0.4, (1000, 2))]), dtype=torch.float32)
    m1 = huan_luyen(X, 1.0); m0 = huan_luyen(X, 0.0)
    with torch.no_grad():
        _, mu1, lv1 = m1(X); z1 = mu1 + torch.exp(0.5 * lv1) * torch.randn_like(mu1)
        _, mu0, lv0 = m0(X); z0 = mu0 + torch.exp(0.5 * lv0) * torch.randn_like(mu0)
        sinh = m1.dec(torch.randn(500, 2)); d = torch.cdist(sinh, X).min(1).values.mean().item()
    print(f"β=1: mean z {z1.mean(0).numpy().round(2)}, std z {z1.std(0).numpy().round(2)}; β=0: std z {z0.std(0).numpy().round(2)}; khoảng cách mẫu sinh {d:.3f}")
    assert z1.mean(0).abs().max() < 0.3 and (z1.std(0) - 1).abs().max() < 0.3 and d < 0.5
    assert (z0.std(0) - 1).abs().max() > (z1.std(0) - 1).abs().max()
    print("OK")
