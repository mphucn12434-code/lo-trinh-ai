import hashlib


def bam(*phan):
    return hashlib.sha256("\x00".join(phan).encode("utf-8")).hexdigest()


def tep_duoc_chep(lenh, tep):
    """COPY <nguồn> <đích>: trả về các tệp mà lệnh này đọc."""
    nguon = lenh.split()[1]
    return sorted(tep) if nguon == "." else [nguon]


def dung(dockerfile, tep, cache):
    khoa, chay_lai = "", []
    for lenh in dockerfile:
        phan = [khoa, lenh]
        if lenh.startswith("COPY"):
            for ten in tep_duoc_chep(lenh, tep):
                phan += [ten, tep[ten]]
        khoa = bam(*phan)
        if khoa not in cache:
            chay_lai.append(lenh)
            cache.add(khoa)
    return chay_lai


A = ["FROM python:3.12-slim", "WORKDIR /app", "COPY . .",
     "RUN pip install -r requirements.txt", 'CMD ["python", "main.py"]']
B = ["FROM python:3.12-slim", "WORKDIR /app", "COPY requirements.txt .",
     "RUN pip install -r requirements.txt", "COPY . .", 'CMD ["python", "main.py"]']

if __name__ == "__main__":
    ket_qua = {}
    for ten, df in (("A", A), ("B", B)):
        tep = {"requirements.txt": "fastapi==0.115.0", "main.py": "print(1)"}
        cache = set()
        assert dung(df, tep, cache) == df          # lần đầu: chạy hết
        assert dung(df, tep, cache) == []          # không đổi gì: dùng cache hết
        tep["main.py"] = "print(2)"
        ket_qua[ten] = dung(df, tep, cache)
        print(f"{ten}: sửa main.py, chạy lại {len(ket_qua[ten])} lệnh: {ket_qua[ten]}")
    cai = "RUN pip install -r requirements.txt"
    assert cai in ket_qua["A"] and cai not in ket_qua["B"]
    print("OK")
