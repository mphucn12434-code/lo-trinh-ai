def tham_so(r_min, r_max, q_min=-128, q_max=127):
    S = (r_max - r_min) / (q_max - q_min)
    return S, round(q_min - r_min / S)


def luong_tu(r, S, Z):
    return max(-128, min(127, round(r / S) + Z))


if __name__ == "__main__":
    S, Z = tham_so(-1.0, 3.0)
    print(f"S = {S:.6f}, Z = {Z}")
    for r in (0.0, 1.0, 2.5, 3.4):
        q = luong_tu(r, S, Z); r2 = S * (q - Z)
        print(f"r = {r}: q = {q}, giải ra {r2:.5f}, sai số {r2 - r:+.4f}")
        assert r > 3 or abs(r2 - r) <= S / 2 + 1e-9
    assert Z == -64 and [luong_tu(r, S, Z) for r in (0, 1.0, 2.5, 3.4)] == [-64, 0, 95, 127]
    gb = {b: 7e9 * b / 8 / 1e9 for b in (16, 8, 4)}
    print("7 tỉ tham số, GB theo số bit:", gb)
    assert gb == {16: 14.0, 8: 7.0, 4: 3.5}
    print("OK")
