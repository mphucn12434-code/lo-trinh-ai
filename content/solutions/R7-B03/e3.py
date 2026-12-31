import statistics as st
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(2)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X / 16, y, train_size=200, random_state=0, stratify=y)
Xtr, Xte = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xte))
ytr, yte = torch.tensor(ytr), torch.tensor(yte)


def dich(x):
    """Dịch cả lô ảnh tối đa một điểm ảnh theo mỗi chiều, phần trống điền 0."""
    dy, dx = (int(v) for v in torch.randint(-1, 2, (2,)))
    anh = torch.nn.functional.pad(x.view(-1, 1, 8, 8), (1, 1, 1, 1))
    return anh[:, :, 1 + dy:9 + dy, 1 + dx:9 + dx].reshape(-1, 64)


def chay(seed, wd=0.0, p=0.0, tang_cuong=False, buoc=400):
    torch.manual_seed(seed)
    mang = torch.nn.Sequential(torch.nn.Linear(64, 256), torch.nn.ReLU(), torch.nn.Dropout(p), torch.nn.Linear(256, 10))
    opt = torch.optim.AdamW(mang.parameters(), lr=0.003, weight_decay=wd)
    for _ in range(buoc):
        i = torch.randint(0, len(Xtr), (32,))
        opt.zero_grad()
        torch.nn.functional.cross_entropy(mang(dich(Xtr[i]) if tang_cuong else Xtr[i]), ytr[i]).backward()
        opt.step()
    mang.eval()
    with torch.no_grad():
        return (mang(Xte).argmax(1) == yte).float().mean().item()


if __name__ == "__main__":
    CH = {"không điều chuẩn": {}, "weight decay 0,1": {"wd": 0.1}, "dropout 0,5": {"p": 0.5}, "tăng cường dữ liệu": {"tang_cuong": True}}
    kq = {ten: [chay(s, **c) for s in range(5)] for ten, c in CH.items()}
    goc = st.mean(kq["không điều chuẩn"])
    for ten, a in kq.items():
        chenh, lech = st.mean(a) - goc, max(st.stdev(a), st.stdev(kq["không điều chuẩn"]))
        ket = "mốc so sánh" if ten == "không điều chuẩn" else ("khác biệt rõ" if abs(chenh) > 2 * lech else "chưa đủ bằng chứng")
        print(f"{ten:20s} {st.mean(a):.4f} ± {st.stdev(a):.4f}  chênh {chenh:+.4f}  {ket}")
    assert st.mean(kq["tăng cường dữ liệu"]) < goc - 0.01      # dịch ảnh hại ở bộ dữ liệu đã căn giữa
    assert abs(st.mean(kq["dropout 0,5"]) - goc) < 0.01
    print("OK")
