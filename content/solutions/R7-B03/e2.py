import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(2)
X, y = load_digits(return_X_y=True)
Xtr, Xva, ytr, yva = train_test_split(X / 16, y, test_size=0.4, random_state=0, stratify=y)
Xtr, Xva = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xva))
ytr, yva = torch.tensor(ytr), torch.tensor(yva)
TOI_UU = {"SGD": lambda p, lr: torch.optim.SGD(p, lr=lr),
          "SGD + momentum": lambda p, lr: torch.optim.SGD(p, lr=lr, momentum=0.9),
          "Adam": lambda p, lr: torch.optim.Adam(p, lr=lr)}


def huan_luyen(ten, lr, seed, epoch=8, lo=32):
    torch.manual_seed(seed)
    mang = torch.nn.Sequential(torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, 10))
    opt = TOI_UU[ten](mang.parameters(), lr)
    for _ in range(epoch):
        for i in torch.randperm(len(Xtr)).split(lo):
            opt.zero_grad()
            torch.nn.functional.cross_entropy(mang(Xtr[i]), ytr[i]).backward()
            opt.step()
    with torch.no_grad():
        return (mang(Xva).argmax(1) == yva).float().mean().item()


if __name__ == "__main__":
    LR = [0.001, 0.01, 0.1, 1.0]
    bang = {ten: [sum(huan_luyen(ten, lr, s) for s in range(3)) / 3 for lr in LR] for ten in TOI_UU}
    print("| bộ tối ưu | " + " | ".join(f"lr={lr}" for lr in LR) + " |\n|" + "---|" * 5)
    for ten, hang in bang.items():
        print(f"| {ten} | " + " | ".join(f"{a:.3f}" for a in hang) + " |")
    tot = {ten: LR[max(range(4), key=lambda i: hang[i])] for ten, hang in bang.items()}
    print("learning rate tốt nhất:", tot)
    assert tot["Adam"] < tot["SGD"] and min(bang["Adam"]) < 0.5 and max(map(max, bang.values())) > 0.95
    print("OK")
