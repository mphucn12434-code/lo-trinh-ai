def chia_nhom(ten, kich_thuoc):
    """Chia danh sách tên thành các nhóm liên tiếp.

    Yêu cầu: kich_thuoc là số nguyên dương.
    Hiệu ứng: trả về list các list; nối các nhóm theo thứ tự thì được lại ten;
              mọi nhóm trừ nhóm cuối có đúng kich_thuoc phần tử; ten không bị sửa.
    Ném: ValueError nếu kich_thuoc không phải số nguyên dương.
    """
    if not isinstance(kich_thuoc, int) or isinstance(kich_thuoc, bool) or kich_thuoc <= 0:
        raise ValueError("kich_thuoc phải là số nguyên dương")
    return [ten[i:i + kich_thuoc] for i in range(0, len(ten), kich_thuoc)]


if __name__ == "__main__":
    assert chia_nhom([], 3) == []
    assert chia_nhom(["An"], 1) == [["An"]]
    assert chia_nhom(["An", "Bình"], 5) == [["An", "Bình"]]
    assert chia_nhom(["a", "b", "c", "d"], 2) == [["a", "b"], ["c", "d"]]
    assert chia_nhom(["a", "b", "c", "d", "e"], 2) == [["a", "b"], ["c", "d"], ["e"]]
    goc = ["x", "y", "z"]; ban_sao = list(goc)
    chia_nhom(goc, 2)
    assert goc == ban_sao, "không được sửa đầu vào"
    for xau in (0, -2, 2.5, "3", True):
        try:
            chia_nhom(["a"], xau)
        except ValueError:
            pass
        else:
            raise AssertionError(f"phải ném ValueError với {xau!r}")
    print("OK")
