from statistics import NormalDist

if __name__ == "__main__":
    d = NormalDist(6.5, 1.2)
    trong_1 = d.cdf(7.7) - d.cdf(5.3)
    trong_2 = d.cdf(8.9) - d.cdf(4.1)
    tren = 1 - d.cdf(8.9)
    print(f"{trong_1:.4f} {trong_2:.4f} {tren:.4f}")
    assert round(trong_1, 4) == 0.6827
    assert round(trong_2, 4) == 0.9545
    assert round(tren, 4) == 0.0228
    z = NormalDist().inv_cdf(0.975)
    print(f"95% ứng với {z:.2f} độ lệch chuẩn")
    assert round(z, 2) == 1.96
    print("OK")
