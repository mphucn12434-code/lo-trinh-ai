import numpy as np
import torch
from torch import nn

torch.set_num_threads(2)


def mang(seed):
    torch.manual_seed(seed); return nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))


if __name__ == "__main__":
    rng = np.random.default_rng(20)
    X = torch.tensor(rng.uniform(-1, 1, (600, 2)), dtype=torch.float32); y = ((X[:, 1] > 0.5 * torch.sin(3 * X[:, 0])).float())[:, None]
    models = []
    for seed in range(5):
        m = mang(seed); opt = torch.optim.Adam(m.parameters(), lr=0.01); lf = nn.BCEWithLogitsLoss()
        for _ in range(300):
            opt.zero_grad(); lf(m(X), y).backward(); opt.step()
        models.append(m.eval())
    g = torch.tensor(np.stack(np.meshgrid(np.linspace(-3, 3, 61), np.linspace(-3, 3, 61)), -1).reshape(-1, 2), dtype=torch.float32)
    with torch.no_grad():
        P = torch.stack([torch.sigmoid(m(g))[:, 0] for m in models])
    bat_dong = P.std(0).numpy(); ngoai = (g.abs().max(1).values > 2).numpy(); trong = (g.abs().max(1).values <= 1).numpy()
    tu_tin_don = np.mean((P[0].numpy()[ngoai] < 0.05) | (P[0].numpy()[ngoai] > 0.95))
    print(f"bất đồng: trong {bat_dong[trong].mean():.3f}, ngoài {bat_dong[ngoai].mean():.3f}; mạng đơn tự tin ở vùng ngoài: {tu_tin_don:.2f}")
    assert bat_dong[ngoai].mean() > 2 * bat_dong[trong].mean() and tu_tin_don > 0.5
    print("OK")
