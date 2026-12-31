import numpy as np
import torch
import torch.nn.functional as F


def conv2d_numpy(X, W, b, stride=1, padding=0):
    N, C, H, Wd = X.shape; Fo, _, k, _ = W.shape
    Xp = np.pad(X, ((0, 0), (0, 0), (padding, padding), (padding, padding)))
    Ho = (H - k + 2 * padding) // stride + 1; Wo = (Wd - k + 2 * padding) // stride + 1
    out = np.zeros((N, Fo, Ho, Wo))
    for i in range(Ho):
        for j in range(Wo):
            khoi = Xp[:, :, i * stride:i * stride + k, j * stride:j * stride + k]
            out[:, :, i, j] = np.tensordot(khoi, W, axes=([1, 2, 3], [1, 2, 3])) + b
    return out


def maxpool2d_numpy(X, k):
    N, C, H, Wd = X.shape; Ho, Wo = H // k, Wd // k
    return X[:, :, :Ho * k, :Wo * k].reshape(N, C, Ho, k, Wo, k).max(axis=(3, 5))


if __name__ == "__main__":
    rng = np.random.default_rng(2)
    X = rng.normal(size=(2, 3, 7, 7)); W = rng.normal(size=(4, 3, 3, 3)); b = rng.normal(size=4)
    for s, p in ((1, 0), (2, 1)):
        mine = conv2d_numpy(X, W, b, s, p)
        ref = F.conv2d(torch.tensor(X), torch.tensor(W), torch.tensor(b), stride=s, padding=p).numpy()
        assert mine.shape == ref.shape and np.abs(mine - ref).max() < 1e-5, (s, p)
    mp = maxpool2d_numpy(X, 2); assert np.allclose(mp, F.max_pool2d(torch.tensor(X), 2).numpy())
    anh = rng.normal(size=(1, 1, 28, 28))
    c1 = conv2d_numpy(anh, rng.normal(size=(8, 1, 5, 5)), np.zeros(8)); assert c1.shape == (1, 8, 24, 24)
    assert maxpool2d_numpy(c1, 2).shape == (1, 8, 12, 12)
    print("OK")
