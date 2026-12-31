import copy
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(2)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X / 16, y, test_size=0.3, random_state=0, stratify=y)
Xtr, Xte = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xte))
ytr, yte = torch.tensor(ytr), torch.tensor(yte)


def huan_luyen(mang, epoch, lr, mat_na=None):
    opt = torch.optim.Adam(mang.parameters(), lr=lr)
    for _ in range(epoch):
        for i in torch.randperm(len(Xtr)).split(32):
            opt.zero_grad()
            torch.nn.functional.cross_entropy(mang(Xtr[i]), ytr[i]).backward()
            opt.step()
            if mat_na:
                ap(mang, mat_na)


@torch.no_grad()
def ap(mang, mat_na):
    for ten, p in mang.named_parameters():
        if ten in mat_na:
            p.mul_(mat_na[ten])


@torch.no_grad()
def do(mang):
    return (mang(Xte).argmax(1) == yte).float().mean().item()


def tao_mat_na(mang, ti_le):
    trong_so = {t: p for t, p in mang.named_parameters() if p.dim() == 2}
    nguong = torch.quantile(torch.cat([p.detach().abs().flatten() for p in trong_so.values()]), ti_le)
    return {t: (p.detach().abs() > nguong).float() for t, p in trong_so.items()}


if __name__ == "__main__":
    torch.manual_seed(0)
    goc = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 64), torch.nn.ReLU(), torch.nn.Linear(64, 10))
    huan_luyen(goc, 25, 0.002)
    a0 = do(goc)
    print(f"mạng gốc: {a0:.3f}\n| cắt | ngay sau cắt | sau tinh chỉnh | trọng số khác 0 |\n|---|---|---|---|")
    kq = {}
    for ti_le in (0.5, 0.8, 0.9, 0.95):
        mang = copy.deepcopy(goc); mat_na = tao_mat_na(mang, ti_le)
        ap(mang, mat_na); ngay = do(mang)
        huan_luyen(mang, 10, 0.001, mat_na)
        khac0 = sum(int((p != 0).sum()) for t, p in mang.named_parameters() if t in mat_na)
        kq[ti_le] = (ngay, do(mang))
        print(f"| {ti_le:.0%} | {ngay:.3f} | {kq[ti_le][1]:.3f} | {khac0} |")
    dat = [t for t, (_, sau) in kq.items() if sau >= a0 - 0.01]
    print(f"cắt được tới {max(dat):.0%} mà giảm không quá 1 điểm phần trăm")
    assert max(dat) >= 0.8 and kq[0.95][1] > kq[0.95][0] + 0.05
    print("OK")
