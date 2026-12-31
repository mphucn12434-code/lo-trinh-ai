import statistics as st
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits

torch.set_num_threads(2)
torch.manual_seed(0)
X, y = load_digits(return_X_y=True)
X, y = torch.tensor(X / 16, dtype=torch.float32), torch.tensor(y)
tron = torch.randperm(len(X))
test, thay_hoc, it_nhan, khong_nhan = tron[:400], tron[400:1100], tron[1100:1180], tron[1180:]
khong_nhan = torch.cat([thay_hoc, khong_nhan])       # trò chỉ dùng ảnh ở đây, không dùng nhãn


def mang(an):
    return torch.nn.Sequential(torch.nn.Linear(64, an), torch.nn.ReLU(), torch.nn.Linear(an, 10))


def hoc(m, chi_so, mat_mat, buoc=1200, lr=0.005):
    opt = torch.optim.Adam(m.parameters(), lr)
    for _ in range(buoc):
        i = chi_so[torch.randint(0, len(chi_so), (32,))]
        opt.zero_grad(); mat_mat(m(X[i]), i).backward(); opt.step()
    return m


@torch.no_grad()
def acc(m):
    return (m(X[test]).argmax(1) == y[test]).float().mean().item()


if __name__ == "__main__":
    nhan_that = lambda z, i: F.cross_entropy(z, y[i])
    thay = hoc(mang(256), thay_hoc, nhan_that)
    with torch.no_grad():
        logit_thay = thay(X)
    T = 3.0
    chung_cat = lambda z, i: F.kl_div(F.log_softmax(z / T, 1), F.softmax(logit_thay[i] / T, 1), reduction="batchmean") * T * T

    a, b = [], []
    for s in range(5):
        torch.manual_seed(s); a.append(acc(hoc(mang(16), it_nhan, nhan_that)))
        torch.manual_seed(s); b.append(acc(hoc(mang(16), khong_nhan, chung_cat)))
    dem = lambda m: sum(p.numel() for p in m.parameters())
    print(f"thầy: {dem(thay)} tham số, {acc(thay):.3f}")
    print(f"trò học 80 nhãn thật:   {dem(mang(16))} tham số, {st.mean(a):.3f} ± {st.stdev(a):.3f}")
    print(f"trò học nhãn mềm của thầy: {dem(mang(16))} tham số, {st.mean(b):.3f} ± {st.stdev(b):.3f}")
    assert st.mean(b) > st.mean(a) + 0.03 and dem(thay) > 10 * dem(mang(16))
    print("OK")
