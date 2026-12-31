import numpy as np


def softmax(z, T=1.0):
    e = np.exp(np.array(z) / T - max(z) / T)
    return e / e.sum()


def kv_cache(lop, dau, chieu, token, byte=2, lo=1):
    return 2 * lop * dau * chieu * token * byte * lo


if __name__ == "__main__":
    p1, p4 = softmax([4, 2, 0]), softmax([4, 2, 0], 4)
    print("T = 1:", p1.round(3), " T = 4:", p4.round(3))
    assert p1.round(3).tolist() == [0.867, 0.117, 0.016] and p4.round(3).tolist() == [0.506, 0.307, 0.186]
    mot = kv_cache(32, 32, 128, 4096)
    print("KV cache một chuỗi:", mot / 2**30, "GiB; tám chuỗi:", kv_cache(32, 32, 128, 4096, lo=8) / 2**30, "GiB")
    assert mot == 2147483648
    print("OK")
