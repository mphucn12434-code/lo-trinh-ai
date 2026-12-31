import os
import tempfile
import numpy as np
import torch
from datasets import Dataset
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import (BertConfig, BertForSequenceClassification, DataCollatorWithPadding, PreTrainedTokenizerFast, Trainer, TrainingArguments)

torch.manual_seed(7); torch.set_num_threads(2)
CHUNG = "đội làm app cho lớp và trường với demo buổi chiều".split()
TOT = "mượt đẹp nhanh ổn định hữu ích rõ ràng".split(); XAU = "treo lỗi chậm rối crash sai".split()


def sinh(rng, n):
    cau, nhan = [], []
    for i in range(n):
        y = int(rng.integers(2)); tu = list(rng.choice(CHUNG, 5)) + list(rng.choice(TOT if y else XAU, 2)); rng.shuffle(tu)
        cau.append(" ".join(tu)); nhan.append(y)
    return {"text": cau, "label": nhan}


def compute_metrics(ep):
    return {"accuracy": float((ep.predictions.argmax(-1) == ep.label_ids).mean())}


if __name__ == "__main__":
    rng = np.random.default_rng(7); ds = Dataset.from_dict(sinh(rng, 400)).train_test_split(test_size=0.25, seed=7)
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(ds["train"]["text"], trainers.BpeTrainer(vocab_size=300, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    tok = ds.map(lambda b: tokenizer(b["text"], truncation=True, max_length=32), batched=True)
    cfg = BertConfig(vocab_size=tokenizer.vocab_size, hidden_size=64, num_hidden_layers=2, num_attention_heads=4, intermediate_size=128, max_position_embeddings=64, num_labels=2, pad_token_id=tokenizer.pad_token_id)
    model = BertForSequenceClassification(cfg); out = tempfile.mkdtemp()
    args = TrainingArguments(output_dir=out, eval_strategy="epoch", save_strategy="epoch", report_to="none", learning_rate=1e-3, num_train_epochs=8, per_device_train_batch_size=16, per_device_eval_batch_size=64, logging_steps=10, seed=7, use_cpu=True, save_total_limit=2)
    trainer = Trainer(model=model, args=args, train_dataset=tok["train"], eval_dataset=tok["test"], data_collator=DataCollatorWithPadding(tokenizer), processing_class=tokenizer, compute_metrics=compute_metrics)
    trainer.train(); kq = trainer.evaluate()
    evals = [l for l in trainer.state.log_history if "eval_accuracy" in l]
    print(f"accuracy test {kq['eval_accuracy']:.3f}; {len(evals)} lần eval; checkpoint: {sorted(d for d in os.listdir(out) if d.startswith('checkpoint'))}")
    assert kq["eval_accuracy"] > 0.85 and len(evals) >= 8 and any(d.startswith("checkpoint") for d in os.listdir(out))
    print("OK")
