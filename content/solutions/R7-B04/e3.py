import copy
import statistics as st
import time
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(1)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X / 16, y, test_size=0.3, random_state=0, stratify=y)
Xtr, Xte = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xte))
ytr, yte = torch.tensor(ytr), torch.tensor(yte)


def huan_luyen(mang, epoch, lr=0.002):
    opt = torch.optim.Adam(mang.parameters(), lr=lr)
    for _ in range(epoch):
        for i in torch.randperm(len(Xtr)).split(32):
            opt.zero_grad(); torch.nn.functional.cross_entropy(mang(Xtr[i]), ytr[i]).backward(); opt.step()


@torch.no_grad()
def do(mang):
    lo = Xte.repeat(8, 1)
    t = []
    for _ in range(60):
        t0 = time.perf_counter(); mang(lo); t.append((time.perf_counter() - t0) * 1000)
    mac = sum(l.weight.numel() for l in mang if hasattr(l, "weight"))
    return (mang(Xte).argmax(1) == yte).float().mean().item(), mac, st.median(t[10:])


if __name__ == "__main__":
    torch.manual_seed(0)
    goc = torch.nn.Sequential(torch.nn.Linear(64, 512), torch.nn.ReLU(), torch.nn.Linear(512, 10))
    huan_luyen(goc, 15)
    W1, W2 = goc[0].weight.data, goc[2].weight.data

    diem = W1.norm(dim=1) * W2.norm(dim=0)
    giu = diem.topk(128).indices
    nho = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 10))
    nho[0].weight.data, nho[0].bias.data = W1[giu].clone(), goc[0].bias.data[giu].clone()
    nho[2].weight.data, nho[2].bias.data = W2[:, giu].clone(), goc[2].bias.data.clone()
    truoc_tinh_chinh = do(nho)[0]
    huan_luyen(nho, 8, 0.001)

    roi_rac = copy.deepcopy(goc)
    for lop in (roi_rac[0], roi_rac[2]):
        w = lop.weight.data
        w[w.abs() < torch.quantile(w.abs().flatten(), 0.75)] = 0

    print("| bản | độ chính xác | MAC mỗi mẫu | ms mỗi lô |\n|---|---|---|---|")
    kq = {}
    for ten, m in (("gốc", goc), ("cắt rời rạc 75%", roi_rac), ("cắt cấu trúc 75%", nho)):
        kq[ten] = do(m); print(f"| {ten} | {kq[ten][0]:.3f} | {kq[ten][1]} | {kq[ten][2]:.2f} |")
    print(f"bản cấu trúc trước tinh chỉnh: {truoc_tinh_chinh:.3f}")
    assert kq["cắt cấu trúc 75%"][1] * 4 == kq["gốc"][1] == kq["cắt rời rạc 75%"][1]
    assert kq["cắt cấu trúc 75%"][0] > kq["gốc"][0] - 0.02
    print("OK")
