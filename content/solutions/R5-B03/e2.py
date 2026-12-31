import hashlib
import string
from collections import Counter

TAN_SUAT_ANH = {"a": 8.2, "b": 1.5, "c": 2.8, "d": 4.3, "e": 12.7, "f": 2.2, "g": 2.0, "h": 6.1, "i": 7.0, "j": 0.15, "k": 0.77, "l": 4.0, "m": 2.4, "n": 6.7, "o": 7.5, "p": 1.9, "q": 0.095, "r": 6.0, "s": 6.3, "t": 9.1, "u": 2.8, "v": 0.98, "w": 2.4, "x": 0.15, "y": 2.0, "z": 0.074}
VAN_BAN = ("the student wrote a small assistant that reads the rules of the contest and answers questions from the teams. every answer must cite the source so that anyone can check it. "
           "when the data is missing the assistant says that it does not know and points to the organizers. the team tests the assistant with twenty questions and keeps a log of every failure. "
           "security is a goal together with a threat model and a mechanism. systems fail when their assumptions are wrong and not only when the code has a bug. ") * 6


def caesar(vb, k):
    return "".join(chr((ord(c) - 97 + k) % 26 + 97) if c in string.ascii_lowercase else c for c in vb)


def chi_binh_phuong(vb):
    chu = [c for c in vb if c in string.ascii_lowercase]; n = len(chu); dem = Counter(chu)
    return sum((dem[c] - n * TAN_SUAT_ANH[c] / 100) ** 2 / (n * TAN_SUAT_ANH[c] / 100) for c in string.ascii_lowercase)


def khoi_phuc_khoa(ban_ma):
    return min(range(26), key=lambda k: chi_binh_phuong(caesar(ban_ma, -k)))


def ma_hoa_hien_dai(vb, khoa=b"khoa-minh-hoa"):
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        import os
        kh = hashlib.sha256(khoa).digest(); return AESGCM(kh).encrypt(os.urandom(12), vb.encode(), None), "AES-GCM"
    except ImportError:
        dong = b"".join(hashlib.sha256(khoa + i.to_bytes(4, "big")).digest() for i in range(len(vb) // 32 + 1))
        return bytes(a ^ b for a, b in zip(vb.encode(), dong)), "mô phỏng dòng khoá SHA-256 (không dùng thật)"


def chi_binh_phuong_byte(b):
    dem = Counter(b); ky_vong = len(b) / 256; return sum((dem.get(i, 0) - ky_vong) ** 2 / ky_vong for i in range(256))


if __name__ == "__main__":
    dung = sum(khoi_phuc_khoa(caesar(VAN_BAN, k)) == k for k in range(26)); print(f"khôi phục khoá Caesar bằng tần suất: {dung}/26")
    ban_ma, cach = ma_hoa_hien_dai(VAN_BAN); x2_co_dien = chi_binh_phuong_byte(caesar(VAN_BAN, 7).encode()); x2_hien_dai = chi_binh_phuong_byte(ban_ma)
    print(f"{cach}: chi bình phương byte so với đều {x2_hien_dai:.0f}, Caesar {x2_co_dien:.0f}")
    assert dung == 26 and x2_hien_dai < x2_co_dien / 10
    print("OK")
