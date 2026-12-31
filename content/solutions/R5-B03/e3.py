import hashlib
import hmac
import secrets
import time

VONG_HIEN_TAI = 200_000


def bam_mat_khau(mk, vong=VONG_HIEN_TAI):
    muoi = secrets.token_bytes(16); h = hashlib.pbkdf2_hmac("sha256", mk.encode(), muoi, vong)
    return f"pbkdf2_sha256${vong}${muoi.hex()}${h.hex()}"


def xac_thuc(mk, ban_ghi):
    _, vong, muoi, h = ban_ghi.split("$"); thu = hashlib.pbkdf2_hmac("sha256", mk.encode(), bytes.fromhex(muoi), int(vong))
    return hmac.compare_digest(thu.hex(), h)


def can_nang_cap(ban_ghi, vong=VONG_HIEN_TAI):
    return int(ban_ghi.split("$")[1]) < vong


if __name__ == "__main__":
    a, b = bam_mat_khau("matkhau-chung"), bam_mat_khau("matkhau-chung"); assert a != b and xac_thuc("matkhau-chung", a) and not xac_thuc("sai", a)
    cu = bam_mat_khau("x", vong=20_000); assert can_nang_cap(cu) and not can_nang_cap(a)
    t = time.perf_counter(); xac_thuc("matkhau-chung", a); ms = (time.perf_counter() - t) * 1000
    print(f"một lần kiểm với {VONG_HIEN_TAI} vòng: {ms:.0f} ms (chọn số vòng sao cho 50 đến 200 ms trên máy triển khai)")
    print("OK")
