import numpy as np
import torch
from datasets import Dataset
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from torch.utils.data import DataLoader
from transformers import BertConfig, BertForSequenceClassification, DataCollatorWithPadding, PreTrainedTokenizerFast, get_scheduler

torch.manual_seed(9); torch.set_num_threads(2)
CHUNG = "đội làm app cho lớp và trường với demo buổi chiều".split(); TOT = "mượt đẹp nhanh ổn định hữu ích rõ ràng".split(); XAU = "treo lỗi chậm rối crash sai".split()


def sinh(rng, n):
    cau, nhan = [], []
    for _ in range(n):
        y = int(rng.integers(2)); tu = list(rng.choice(CHUNG, 5)) + list(rng.choice(TOT if y else XAU, 2)); rng.shuffle(tu); cau.append(" ".join(tu)); nhan.append(y)
    return {"text": cau, "label": nhan}


def chan_doan(ls):
    tr, ev = ls["train_loss_epoch"], ls["eval_loss"]
    if ev[-1] > min(ev) + 0.05 and tr[-1] < tr[0]:
        return "overfit"
    if ev[-1] > 0.5 and tr[-1] > 0.5:
        return "underfit"
    return "healthy"


if __name__ == "__main__":
    rng = np.random.default_rng(9); ds = Dataset.from_dict(sinh(rng, 400)).train_test_split(test_size=0.25, seed=9)
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(ds["train"]["text"], trainers.BpeTrainer(vocab_size=300, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    tok = ds.map(lambda b: tokenizer(b["text"], truncation=True, max_length=32), batched=True, remove_columns=["text"]).rename_column("label", "labels")
    coll = DataCollatorWithPadding(tokenizer); ltr = DataLoader(tok["train"], batch_size=16, shuffle=True, collate_fn=coll); lte = DataLoader(tok["test"], batch_size=64, collate_fn=coll)
    model = BertForSequenceClassification(BertConfig(vocab_size=tokenizer.vocab_size, hidden_size=64, num_hidden_layers=2, num_attention_heads=4, intermediate_size=128, max_position_embeddings=64, num_labels=2, pad_token_id=tokenizer.pad_token_id))
    epochs = 8; opt = torch.optim.AdamW(model.parameters(), lr=1e-3); tong_buoc = epochs * len(ltr)
    sch = get_scheduler("linear", opt, num_warmup_steps=tong_buoc // 10, num_training_steps=tong_buoc)
    ls = {"train_loss": [], "lr": [], "train_loss_epoch": [], "eval_loss": [], "eval_acc": []}
    for ep in range(epochs):
        model.train(); losses = []
        for b in ltr:
            out = model(**b); out.loss.backward(); opt.step(); sch.step(); opt.zero_grad(); losses.append(out.loss.item()); ls["lr"].append(sch.get_last_lr()[0])
        ls["train_loss"] += losses; ls["train_loss_epoch"].append(float(np.mean(losses)))
        model.eval(); el, dung, n = 0.0, 0, 0
        with torch.no_grad():
            for b in lte:
                out = model(**b); el += out.loss.item() * len(b["labels"]); dung += (out.logits.argmax(-1) == b["labels"]).sum().item(); n += len(b["labels"])
        ls["eval_loss"].append(el / n); ls["eval_acc"].append(dung / n)
    lr = np.array(ls["lr"]); dinh = lr.argmax()
    print(f"lr đỉnh tại bước {dinh}/{len(lr)}, lr cuối {lr[-1]:.2e}; eval acc {ls['eval_acc']}; chẩn đoán: {chan_doan(ls)}")
    assert dinh == tong_buoc // 10 - 1 and lr[-1] < 1e-6 and ls["eval_acc"][-1] > 0.85 and chan_doan(ls) in ("healthy", "overfit", "underfit")
    print("OK")
