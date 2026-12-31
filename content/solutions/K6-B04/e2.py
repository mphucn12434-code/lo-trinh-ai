import numpy as np
import torch
from torch import nn

H, T = 8, 6


def forward(X, p):
    N = X.shape[0]; hs = [np.zeros((N, H))]
    for t in range(T):
        hs.append(np.tanh(hs[-1] @ p["Wh"].T + X[:, t:t + 1] @ p["Wx"].T + p["b"]))
    z = hs[-1] @ p["Wo"].T + p["bo"]; a = 1 / (1 + np.exp(-z))
    return hs, a


def loss(X, y, p):
    a = np.clip(forward(X, p)[1], 1e-12, 1 - 1e-12); return float(-np.mean(y * np.log(a) + (1 - y) * np.log(1 - a)))


def backward(X, y, p):
    N = X.shape[0]; hs, a = forward(X, p); g = {k: np.zeros_like(v) for k, v in p.items()}
    dz = (a - y) / N; g["Wo"] = dz.T @ hs[-1]; g["bo"] = dz.sum(0)
    dh = dz @ p["Wo"]
    for t in range(T, 0, -1):
        dpre = dh * (1 - hs[t] ** 2)
        g["Wh"] += dpre.T @ hs[t - 1]; g["Wx"] += dpre.T @ X[:, t - 1:t]; g["b"] += dpre.sum(0)
        dh = dpre @ p["Wh"]
    return g


if __name__ == "__main__":
    rng = np.random.default_rng(6)
    X = rng.integers(0, 2, (32, T)).astype(float); y = (X.sum(1) % 2)[:, None]
    p = {"Wh": 0.3 * rng.normal(size=(H, H)), "Wx": 0.3 * rng.normal(size=(H, 1)), "b": np.zeros(H), "Wo": 0.3 * rng.normal(size=(1, H)), "bo": np.zeros(1)}
    g = backward(X, y, p); h = 1e-6
    for ten, idx in (("Wh", (1, 2)), ("Wx", (3, 0)), ("b", (4,)), ("Wo", (0, 5))):
        goc = p[ten][idx]; p[ten][idx] = goc + h; lp = loss(X, y, p); p[ten][idx] = goc - h; lm = loss(X, y, p); p[ten][idx] = goc
        so = (lp - lm) / (2 * h); assert abs(so - g[ten][idx]) / max(abs(so), 1e-8) < 1e-5, (ten, so, g[ten][idx])
    rnn = nn.RNN(1, H, batch_first=True).double(); out = nn.Linear(H, 1).double()
    with torch.no_grad():
        rnn.weight_hh_l0.copy_(torch.tensor(p["Wh"])); rnn.weight_ih_l0.copy_(torch.tensor(p["Wx"])); rnn.bias_ih_l0.copy_(torch.tensor(p["b"])); rnn.bias_hh_l0.zero_()
        out.weight.copy_(torch.tensor(p["Wo"])); out.bias.copy_(torch.tensor(p["bo"]))
    hseq, _ = rnn(torch.tensor(X)[:, :, None]); l_t = nn.BCEWithLogitsLoss()(out(hseq[:, -1]), torch.tensor(y))
    assert abs(l_t.item() - loss(X, y, p)) < 1e-9
    print("OK")
