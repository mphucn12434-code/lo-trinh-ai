import numpy as np
import torch
from sklearn.decomposition import PCA
from torch import nn

torch.manual_seed(12); torch.set_num_threads(2)


def sinh(rng, n):
    t = rng.random(n) * np.pi
    X = np.column_stack([np.sin(k * t) if k % 2 else np.cos(k * t) for k in range(1, 11)]) + 0.05 * rng.normal(size=(n, 10))
    return t, torch.tensor(X, dtype=torch.float32)


if __name__ == "__main__":
    rng = np.random.default_rng(12); ttr, Xtr = sinh(rng, 2000); tte, Xte = sinh(rng, 500)
    enc = nn.Sequential(nn.Linear(10, 16), nn.Tanh(), nn.Linear(16, 1)); dec = nn.Sequential(nn.Linear(1, 16), nn.Tanh(), nn.Linear(16, 10))
    opt = torch.optim.Adam(list(enc.parameters()) + list(dec.parameters()), lr=0.01)
    for _ in range(400):
        opt.zero_grad(); loss = ((dec(enc(Xtr)) - Xtr) ** 2).mean(); loss.backward(); opt.step()
    with torch.no_grad():
        mse_ae = ((dec(enc(Xte)) - Xte) ** 2).mean().item(); z = enc(Xte)[:, 0].numpy()
    pca = PCA(1).fit(Xtr.numpy()); mse_pca = ((pca.inverse_transform(pca.transform(Xte.numpy())) - Xte.numpy()) ** 2).mean()
    d = np.abs(z[:, None] - z[None, :]); np.fill_diagonal(d, np.inf); lang_gieng = d.argmin(1)
    dt = np.median(np.abs(tte - tte[lang_gieng])); dt_ngau_nhien = np.median(np.abs(tte - tte[rng.permutation(len(tte))]))
    print(f"MSE: AE {mse_ae:.4f}, PCA 1 chiều {mse_pca:.4f}; trung vị |Δt| láng giềng theo z {dt:.3f} (ngẫu nhiên {dt_ngau_nhien:.2f})")
    assert mse_ae < mse_pca / 3 and dt < 0.2 and dt < dt_ngau_nhien / 4
    print("OK")
