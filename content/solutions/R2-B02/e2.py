TIEU_CHI = ["đam mê", "kỹ năng", "thị trường", "mức đau", "tiếp cận", "khả thi 48h"]
TRONG_SO = [1, 2, 2, 2, 1, 2]
Y_TUONG = {"trợ lý quy chế": [4, 5, 3, 4, 5, 5], "app chấm bài AI": [5, 4, 5, 5, 2, 3], "nền tảng y tế AI": [5, 3, 5, 5, 1, 2], "bot lịch học": [3, 5, 2, 2, 5, 5], "phân loại rác CV": [4, 4, 3, 3, 3, 4]}


def cham(y_tuong, trong_so=TRONG_SO):
    w = [t / sum(trong_so) for t in trong_so]; ket_qua = []
    for ten, diem in y_tuong.items():
        tong = sum(d * wi for d, wi in zip(diem, w)); chet = [TIEU_CHI[i] for i, d in enumerate(diem) if d == 1]
        ket_qua.append({"ten": ten, "diem": round(tong, 2), "loai": bool(chet), "ly_do": ", ".join(chet)})
    return sorted(ket_qua, key=lambda r: (r["loai"], -r["diem"]))


if __name__ == "__main__":
    kq = cham(Y_TUONG)
    print("| hạng | ý tưởng | điểm | loại | lý do |\n|---|---|---|---|---|")
    for i, r in enumerate(kq, 1):
        print(f"| {i} | {r['ten']} | {r['diem']} | {'x' if r['loai'] else ''} | {r['ly_do']} |")
    y_te = next(r for r in kq if r["ten"] == "nền tảng y tế AI"); assert y_te["loai"] and y_te["diem"] >= 3.3
    assert kq[0]["ten"] == "trợ lý quy chế" and not kq[0]["loai"]
    print("OK")
