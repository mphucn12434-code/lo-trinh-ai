import tempfile
from pathlib import Path
import torch
from torch import nn

torch.set_num_threads(2)
VAN = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. mỗi đội có ba thành viên và một mentor. ") * 6
chars = sorted(set(VAN)); idx = {c: i for i, c in enumerate(chars)}; data = torch.tensor([idx[c] for c in VAN]); V = len(chars); L = 24
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


class LM(nn.Module):
    def __init__(self):
        super().__init__(); torch.manual_seed(0); self.emb = nn.Embedding(V, 32); self.lstm = nn.LSTM(32, 64, batch_first=True); self.out = nn.Linear(64, V)

    def forward(self, x):
        return self.out(self.lstm(self.emb(x))[0])


def batch(gen, n=16):
    s = torch.randint(0, len(data) - L - 1, (n,), generator=gen)
    return torch.stack([data[i:i + L] for i in s]).to(DEVICE), torch.stack([data[i + 1:i + L + 1] for i in s]).to(DEVICE)


def luu(ckpt_dir, model, opt, gen, step):
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "gen": gen.get_state(), "step": step, "seed": 0}, Path(ckpt_dir) / "ckpt.pt")


def train_loop(model, steps, accumulation=4, use_amp=True, ckpt_dir=None, luu_moi=20, trang_thai=None):
    opt = torch.optim.AdamW(model.parameters(), lr=0.003); gen = torch.Generator().manual_seed(0); step0 = 0
    if trang_thai:
        model.load_state_dict(trang_thai["model"]); opt.load_state_dict(trang_thai["opt"]); gen.set_state(trang_thai["gen"]); step0 = trang_thai["step"]
    amp = use_amp and DEVICE == "cuda"; scaler = torch.amp.GradScaler(enabled=amp); lf = nn.CrossEntropyLoss()
    for step in range(step0 + 1, steps + 1):
        for _ in range(accumulation):
            x, y = batch(gen)
            with torch.autocast(device_type=DEVICE, dtype=torch.bfloat16, enabled=amp):
                loss = lf(model(x).reshape(-1, V), y.reshape(-1)) / accumulation
            scaler.scale(loss).backward()
        scaler.step(opt); scaler.update(); opt.zero_grad()
        if ckpt_dir and step % luu_moi == 0:
            luu(ckpt_dir, model, opt, gen, step)
    return model


def resume(ckpt_dir, steps):
    tt = torch.load(Path(ckpt_dir) / "ckpt.pt"); m = LM().to(DEVICE); return train_loop(m, steps, ckpt_dir=None, trang_thai=tt)


if __name__ == "__main__":
    d = tempfile.mkdtemp()
    lien = train_loop(LM().to(DEVICE), 40)
    train_loop(LM().to(DEVICE), 20, ckpt_dir=d, luu_moi=20)
    noi = resume(d, 40)
    sai = max((a - b).abs().max().item() for a, b in zip(lien.parameters(), noi.parameters()))
    print(f"thiết bị {DEVICE}; sai khác tham số giữa chạy liền và nạp lại: {sai:.2e}")
    assert sai < 1e-6
    print("OK")
