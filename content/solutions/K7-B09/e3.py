import json
import re
import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(10); torch.set_num_threads(2)
LOP = ["71CSQT", "72CSQT", "70XD1"]; NGAY = ["2027-01-05", "2027-01-06", "2027-01-07"]


def vet(lop, ngay):
    return (f"Câu hỏi: Lớp {lop} ngày {ngay} học gì?\nThought: cần thời khoá biểu.\n"
            f'Action: {{"tool": "tra_thoi_khoa_bieu", "args": {{"ma_lop": "{lop}", "ngay": "{ngay}"}}}}\nObservation:')


if __name__ == "__main__":
    kho = "\n".join(vet(l, n) for l in LOP for n in NGAY for _ in range(6)) + "\n"
    chars = sorted(set(kho) | set("0123456789")); idx = {c: i for i, c in enumerate(chars)}; V = len(chars); L = 96; data = torch.tensor([idx[c] for c in kho])
    m = GPT2LMHeadModel(GPT2Config(vocab_size=V, n_positions=256, n_embd=96, n_layer=2, n_head=4, bos_token_id=0, eos_token_id=0)); opt = torch.optim.AdamW(m.parameters(), lr=0.003); gen = torch.Generator().manual_seed(10)
    for _ in range(300):
        s = torch.randint(0, len(data) - L - 1, (32,), generator=gen); x = torch.stack([data[i:i + L] for i in s])
        opt.zero_grad(); m(x, labels=x).loss.backward(); opt.step()
    m.eval()

    def sinh_den_stop(moi, stop="Observation:", toi_da=160):
        x = torch.tensor([[idx[c] for c in moi]]); ra = moi
        for _ in range(toi_da):
            with torch.no_grad():
                c = m(x[:, -200:]).logits[0, -1].argmax()
            ra += chars[c]; x = torch.cat([x, c.view(1, 1)], 1)
            if ra.endswith(stop):
                return ra[:-len(stop)]
        return ra

    hop_le = 0; cau_hoi = [f"Câu hỏi: Lớp {l} ngày {n} học gì?\n" for l in ["73CSQT", "71CSQT"] for n in ["2027-02-01", "2027-01-06", "2027-03-09", "2027-01-05", "2027-01-07"]] * 2
    for q in cau_hoi:
        ra = sinh_den_stop(q); assert "Observation:" not in ra
        mm = re.search(r"Action:\s*(\{.*\})", ra)
        try:
            a = json.loads(mm.group(1)) if mm else None; hop_le += bool(a and a.get("tool") == "tra_thoi_khoa_bieu" and set(a.get("args", {})) == {"ma_lop", "ngay"})
        except json.JSONDecodeError:
            pass
    print(f"Action JSON hợp lệ: {hop_le}/{len(cau_hoi)}; mô hình ký tự nhỏ chỉ chép mẫu, lớp hay ngày lạ dễ sai, nên agent thật cần LLM lớn hoặc tinh chỉnh có chủ đích")
    print("OK")
