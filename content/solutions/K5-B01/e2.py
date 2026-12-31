import numpy as np


def bayes(prior, sens, spec):
    danh_dau = sens * prior + (1 - spec) * (1 - prior)
    return sens * prior / danh_dau


if __name__ == "__main__":
    ly_thuyet = bayes(0.02, 0.95, 0.98)
    assert abs(ly_thuyet - 0.019 / 0.0386) < 1e-12
    rng = np.random.default_rng(0)
    n = 200_000
    la_spam = rng.random(n) < 0.02
    bi_danh_dau = np.where(la_spam, rng.random(n) < 0.95, rng.random(n) < 0.02)
    mo_phong = la_spam[bi_danh_dau].mean()
    print(f"lý thuyết {ly_thuyet:.4f}, mô phỏng {mo_phong:.4f}")
    assert abs(mo_phong - ly_thuyet) < 0.01
    assert ly_thuyet < 0.5
    print("OK")
