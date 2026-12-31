import secrets
import struct

CHO_PHEP = {"PNG": (b"\x89PNG\r\n\x1a\n", ".png"), "JPEG": (b"\xff\xd8\xff", ".jpg"), "PDF": (b"%PDF", ".pdf")}


def kich_thuoc_png(b):
    return struct.unpack(">II", b[16:24])


def kich_thuoc_jpeg(b):
    i = 2
    while i < min(len(b), 65536) - 9:
        if b[i] != 0xFF:
            return None
        marker = b[i + 1]; do_dai = struct.unpack(">H", b[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", b[i + 5:i + 9]); return w, h
        i += 2 + do_dai
    return None


def kiem_tep_tai_len(b, ten, toi_da_mb=5, diem_anh_toi_da=10_000):
    loai = next((k for k, (ck, _) in CHO_PHEP.items() if b.startswith(ck)), None)
    if loai is None:
        return False, "loại tệp không cho phép", None
    duoi = CHO_PHEP[loai][1]; duoi_goc = "." + ten.rsplit(".", 1)[-1].lower() if "." in ten else ""
    if duoi_goc not in ({".jpeg", ".jpg"} if loai == "JPEG" else {duoi}):
        return False, "đuôi không khớp chữ ký", None
    if len(b) > toi_da_mb * 1024 * 1024:
        return False, "vượt kích thước", None
    kt = kich_thuoc_png(b) if loai == "PNG" else kich_thuoc_jpeg(b) if loai == "JPEG" else None
    if kt and max(kt) > diem_anh_toi_da:
        return False, "kích thước điểm ảnh quá lớn", None
    return True, "ok", secrets.token_hex(8) + duoi


def png_gia(w, h):
    return b"\x89PNG\r\n\x1a\n" + b"\0\0\0\rIHDR" + struct.pack(">II", w, h) + b"\x08\x06\0\0\0" + b"\0" * 8


def jpeg_gia(w, h):
    return b"\xff\xd8\xff\xe0" + struct.pack(">H", 16) + b"JFIF\0" + b"\0" * 9 + b"\xff\xc0" + struct.pack(">H", 17) + b"\x08" + struct.pack(">HH", h, w) + b"\x03" + b"\0" * 9 + b"\xff\xd9"


if __name__ == "__main__":
    ca = [(png_gia(800, 600), "a.png", True, "ok"), (jpeg_gia(1024, 768), "b.jpeg", True, "ok"), (b"%PDF-1.7\n", "c.pdf", True, "ok"),
          (png_gia(800, 600), "a.txt", False, "đuôi không khớp chữ ký"), (b"MZ\x90\0" + b"\0" * 10, "x.png", False, "loại tệp không cho phép"), (png_gia(20_000, 20_000), "to.png", False, "kích thước điểm ảnh quá lớn")]
    for b, ten, mong_ok, mong_ly_do in ca:
        ok, ly_do, ten_moi = kiem_tep_tai_len(b, ten); assert (ok, ly_do) == (mong_ok, mong_ly_do), (ten, ok, ly_do)
        if ok:
            assert ten_moi.endswith(CHO_PHEP[next(k for k, (ck, _) in CHO_PHEP.items() if b.startswith(ck))][1]) and ten_moi != ten
    assert kiem_tep_tai_len(png_gia(1, 1) + b"\0" * (6 * 1024 * 1024), "big.png")[1] == "vượt kích thước"
    print("6 ca và ca kích thước: đúng"); print("OK")
