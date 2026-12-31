import numpy as np

P = np.array([0.4, 0.1, 0.1, 0.1, 0.1, 0.2])
MAT = np.arange(1, 7)

if __name__ == "__main__":
    mu = float((MAT * P).sum()); var = float((MAT ** 2 * P).sum() - mu ** 2)
    assert abs(mu - 3.0) < 1e-12 and abs(var - 4.0) < 1e-12
    rng = np.random.default_rng(1)
    for n in (1, 5, 30, 200):
        tb = rng.choice(MAT, size=(20_000, n), p=P).mean(axis=1)
        assert abs(tb.mean() - mu) < 0.05, (n, tb.mean())
        assert abs(tb.var() - var / n) < 0.1 * var / n + 0.01, (n, tb.var(), var / n)
        if n == 200:
            se = np.sqrt(var / n)
            ti_le = np.mean(np.abs(tb - mu) < 1.96 * se)
            assert abs(ti_le - 0.95) < 0.01, ti_le
            print(f"n=200: {ti_le:.3f} trung bình mẫu nằm trong ±1,96 SE")
    print("OK")
