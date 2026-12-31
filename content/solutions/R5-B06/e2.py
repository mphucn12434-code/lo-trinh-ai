import base64
import codecs
import math
import os
import re
import tempfile
import urllib.parse
from collections import Counter
from pathlib import Path


def doi_co_so(gia_tri, tu, den):
    n = int(gia_tri, {"nhi": 2, "bat": 8, "thap": 10, "hex": 16}[tu]) if tu != "ascii" else int.from_bytes(gia_tri.encode(), "big")
    if den == "ascii":
        return n.to_bytes((n.bit_length() + 7) // 8, "big").decode()
    return {"nhi": bin, "bat": oct, "hex": hex, "thap": str}[den](n).replace("0b", "").replace("0o", "").replace("0x", "")


def giai_ma(s, cach=None):
    cac = {"base64": lambda x: base64.b64decode(x, validate=True).decode(), "hex": lambda x: bytes.fromhex(x).decode(), "rot13": lambda x: codecs.decode(x, "rot13"), "url": lambda x: urllib.parse.unquote(x)}
    if cach:
        return cac[cach](s), cach
    for ten in ("hex", "base64", "url", "rot13"):
        try:
            ra = cac[ten](s)
            if ra.isprintable() and ra != s:
                return ra, ten
        except Exception:
            pass
    return s, None


def tim_trong_tep(duong, mau, ngu_canh=10):
    du_lieu = Path(duong).read_bytes()
    return [(m.start(), du_lieu[max(0, m.start() - ngu_canh):m.end() + ngu_canh]) for m in re.finditer(mau.encode(), du_lieu)]


def entropy(b):
    dem = Counter(b); n = len(b); return -sum(c / n * math.log2(c / n) for c in dem.values()) if n else 0.0


def thong_tin_tep(duong, khoi=1024):
    b = Path(duong).read_bytes()
    return {"kich_thuoc": len(b), "chu_ky": b[:8].hex(), "entropy_khoi": [round(entropy(b[i:i + khoi]), 2) for i in range(0, len(b), khoi)]}


if __name__ == "__main__":
    assert doi_co_so("101010", "nhi", "thap") == "42" and doi_co_so("3D", "hex", "thap") == "61" and doi_co_so("Hi", "ascii", "hex") == "4869"
    assert giai_ma("cGljb0NURg==") == ("picoCTF", "base64") and giai_ma("7069636f") == ("pico", "hex") and giai_ma("cvpb", "rot13") == ("pico", "rot13")
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "t.bin"; vb = ("van ban thuong lap lai nhieu lan " * 40).encode(); p.write_bytes(vb + os.urandom(2048) + b"picoCTF{thu} " + vb)
        kq = tim_trong_tep(p, r"picoCTF\{[^}]+\}"); assert len(kq) == 1 and b"picoCTF{thu}" in kq[0][1]
        tt = thong_tin_tep(p); e = tt["entropy_khoi"]; assert max(e) > 7.5 and min(e) < 5 and tt["kich_thuoc"] == len(vb) * 2 + 2048 + 13
        print("entropy theo khối:", e)
    print("OK")
