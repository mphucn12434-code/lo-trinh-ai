from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from transformers import PreTrainedTokenizerFast

TEMPLATE = ("{% for m in messages %}<|im_start|>{{ m['role'] }}\n{{ m['content'] }}<|im_end|>\n{% endfor %}"
            "{% if add_generation_prompt %}<|im_start|>assistant\n{% endif %}")

if __name__ == "__main__":
    tk = Tokenizer(models.BPE(unk_token="[UNK]")); tk.pre_tokenizer = pre_tokenizers.Whitespace()
    tk.train_from_iterator(["bạn là trợ lý của đội rồng", "xin chào tôi cần tra lịch học hôm nay", "lớp 71CSQT học giải tích lúc 7 giờ"], trainers.BpeTrainer(vocab_size=200, special_tokens=["[UNK]", "[PAD]"]))
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]")
    tokenizer.add_special_tokens({"additional_special_tokens": ["<|im_start|>", "<|im_end|>"]}); tokenizer.chat_template = TEMPLATE
    msgs = [{"role": "system", "content": "bạn là trợ lý của đội rồng"}, {"role": "user", "content": "tra lịch học hôm nay"}, {"role": "assistant", "content": "lớp 71CSQT học giải tích lúc 7 giờ"}]
    chuoi = tokenizer.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    mong = ("<|im_start|>system\nbạn là trợ lý của đội rồng<|im_end|>\n<|im_start|>user\ntra lịch học hôm nay<|im_end|>\n"
            "<|im_start|>assistant\nlớp 71CSQT học giải tích lúc 7 giờ<|im_end|>\n<|im_start|>assistant\n")
    assert chuoi == mong, chuoi
    ids = tokenizer("<|im_start|>")["input_ids"]; assert len(ids) == 1 and ids[0] == tokenizer.convert_tokens_to_ids("<|im_start|>")
    ngan = tokenizer.apply_chat_template(msgs[1:], tokenize=True, add_generation_prompt=True)
    dai = tokenizer.apply_chat_template([{"role": "system", "content": "bạn là trợ lý của đội rồng " * 20}] + msgs[1:], tokenize=True, add_generation_prompt=True)
    n_ngan = len(ngan["input_ids"]) if isinstance(ngan, dict) or hasattr(ngan, "keys") else len(ngan)
    n_dai = len(dai["input_ids"]) if isinstance(dai, dict) or hasattr(dai, "keys") else len(dai)
    print(f"token: không system {n_ngan}, system dài {n_dai}")
    assert n_dai > n_ngan + 50
    print("OK")
