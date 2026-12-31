import numpy as np

if __name__ == "__main__":
    rng = np.random.default_rng(25)
    x = rng.random(500) * 10; y = 3 * x + 2 + rng.normal(size=500)
    x = np.concatenate([x, rng.random(10) * 10]); y = np.concatenate([y, 3 * x[-10:] + 2 + 50])
    Xb = np.column_stack([x, np.ones_like(x)])
    ols = np.linalg.lstsq(Xb, y, rcond=None)[0]
    th = np.zeros(2)
    for t in range(1, 5001):
        th -= (0.05 / np.sqrt(t)) * Xb.T @ np.sign(Xb @ th - y) / len(y)
    print(f"góc thật 3 | OLS {ols[0]:.3f} | MAE {th[0]:.3f}")
    assert abs(th[0] - 3) < abs(ols[0] - 3)
    print("OK")
