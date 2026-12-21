from collections import deque


def bfs(ke, dau, cuoi):
    """Đường đi ít cạnh nhất từ dau tới cuoi, hoặc None."""
    if dau == cuoi:
        return [dau]
    hang_doi = deque([[dau]])
    da_tham = {dau}
    while hang_doi:
        duong = hang_doi.popleft()
        for nut in ke.get(duong[-1], []):
            if nut in da_tham:
                continue
            if nut == cuoi:
                return duong + [nut]
            da_tham.add(nut)
            hang_doi.append(duong + [nut])
    return None


KE = {"cong": ["thu-vien", "cang-tin"], "thu-vien": ["cong", "phong-lab"], "cang-tin": ["cong", "phong-lab"],
      "phong-lab": ["thu-vien", "cang-tin", "ky-tuc"], "ky-tuc": ["phong-lab"], "nha-xe": []}

if __name__ == "__main__":
    duong = bfs(KE, "cong", "ky-tuc")
    print(" -> ".join(duong))
    assert duong == ["cong", "thu-vien", "phong-lab", "ky-tuc"]
    assert bfs(KE, "cong", "nha-xe") is None
    assert bfs(KE, "cong", "cong") == ["cong"]
    assert bfs(KE, "ky-tuc", "cong")[0] == "ky-tuc" and len(bfs(KE, "ky-tuc", "cong")) == 4
    print("OK")
