CANH = [("cong", "thu-vien"), ("cong", "cang-tin"), ("thu-vien", "phong-lab"),
        ("cang-tin", "phong-lab"), ("phong-lab", "ky-tuc")]


def do_thi_vo_huong(canh):
    ke = {}
    for a, b in canh:
        ke.setdefault(a, []).append(b)
        ke.setdefault(b, []).append(a)
    return ke


if __name__ == "__main__":
    ke = do_thi_vo_huong(CANH)
    bac = {nut: len(ds) for nut, ds in ke.items()}
    print(ke)
    assert bac == {"cong": 2, "thu-vien": 2, "cang-tin": 2, "phong-lab": 3, "ky-tuc": 1}
    assert sum(bac.values()) == 2 * len(CANH) == 10
    assert all(a in ke[b] for a in ke for b in ke[a])        # đối xứng
    ke["phong-lab"].remove("cang-tin")                        # cạnh thành một chiều cang-tin -> phong-lab
    assert "phong-lab" in ke["cang-tin"] and "cang-tin" not in ke["phong-lab"]
    print("OK")
