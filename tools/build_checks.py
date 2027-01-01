"""Sinh content/checks.json: dữ liệu để trang web chấm bài tập bằng mã (không dùng AI).

Với mỗi bài tập, từ rubric và lời giải đã soạn, suy ra:
- criteria: từng tiêu chí của rubric kèm điểm (đọc "(N điểm)", "N điểm mỗi ý, tối đa M", "Mỗi câu N điểm").
- pass: số điểm tối thiểu để đạt (đọc "Đạt khi được từ N điểm"; mặc định 60% tổng điểm).
- values: đáp số, con số, tên hàm, chuỗi mà bài làm (hoặc kết quả chạy mã) phải có; lấy từ rubric và lời giải.
- terms: với từng tiêu chí, các từ khoá nội dung (đã bỏ dấu) để so khớp với bài làm.
- fns: tên hàm/lớp mà đề yêu cầu định nghĩa (bài lập trình).

Trang web chấm bằng so khớp: đáp số có mặt, từ khoá của tiêu chí có mặt, mã chạy được và in ra đáp số.
Đây là chấm hình thức, không hiểu nghĩa; giao diện nói rõ điều đó và cho người học tự xác nhận từng tiêu chí sau khi đối chiếu lời giải.

Dùng: python3 tools/build_checks.py
"""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "checks.json"

STOP = set("""
va la cua co duoc khong cho voi trong mot cac nhung bang tu den khi nao thi ma nen de se da dang ve theo tren duoi
dung sai du it nhieu moi tung hai ba bon nam sau bay tam chin muoi diem toi da toi thieu cau y phan bai lam
neu ra vao lai con chi nhu hay hoac vi sao gi ai cung deu rat qua bi boi do day kia no ho ban minh
giai thich neu duoc nhan xet trinh bay ket qua dap so dong in ghi ke ten liet ke chon viet tinh so sanh
co mot doan ma dung dung cho ket hoac tuong ung thay giup dung cach dung can phai
""".split())

ENUM = re.compile(r"^\(?[a-d]\)\s*", re.I)


def bo_dau(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D").lower()


def words(s):
    return re.findall(r"[a-z0-9_]+(?:\.[a-z0-9_]+)*", bo_dau(s))


def split_sentences(text):
    parts = re.split(r"(?<=[.;])\s+(?=[A-ZÀ-Ỹ(\[\dĐ])", text.strip())
    return [p.strip() for p in parts if p.strip()]


POINT = re.compile(r"[:,]?\s*\(?\s*(\d+(?:[.,]\d+)?)\s*điểm(?:\s+mỗi\s+(?:ý|câu|dòng|cặp|mục|phần|bộ|ca|hàm|kết quả|phép|đoạn|bảng|hàng|cột)(?:[^).;]*?)(?:,?\s*tối đa\s+(\d+(?:[.,]\d+)?))?)?\s*\)?", re.I)
PASS = re.compile(r"Đạt khi (?:được )?(?:từ )?(\d+(?:[.,]\d+)?)\s*điểm", re.I)
MOI_CAU = re.compile(r"Mỗi (?:câu|ý|mục|phần|dòng)\s+(\d+(?:[.,]\d+)?)\s*điểm", re.I)
TOI_DA = re.compile(r"tối đa\s+(\d+(?:[.,]\d+)?)", re.I)


def num(s):
    return float(s.replace(",", "."))


def parse_rubric(rubric, prompt):
    sents = split_sentences(rubric)
    criteria = []
    pass_at = None
    for s in sents:
        m = PASS.search(s)
        if m:
            pass_at = num(m.group(1))
            rest = re.sub(r"^\s*(và|,)\s*", "", PASS.sub("", s).strip(" .")).strip()
            if len(rest) >= 12:
                criteria.append({"text": "Điều kiện đạt: " + rest, "points": 0.0, "gate": True})
            continue
        pts = None
        m = MOI_CAU.search(s)
        if m:
            per = num(m.group(1))
            n_items = len(re.findall(r"\(([a-d])\)", prompt)) or 4
            m2 = TOI_DA.search(s)
            pts = num(m2.group(1)) if m2 else per * n_items
            text = "Mỗi câu đúng " + m.group(1) + " điểm"
            criteria.append({"text": text, "points": pts})
            continue
        m = POINT.search(s)
        if m:
            pts = num(m.group(2)) if m.group(2) else num(m.group(1))
            if "mỗi" in m.group(0) and not m.group(2):
                m3 = TOI_DA.search(s)
                if m3:
                    pts = num(m3.group(1))
                else:
                    k = len(re.findall(r"\(([a-d])\)", prompt)) or len(re.findall(r"\b(hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\b", s, re.I)) and {"hai": 2, "ba": 3, "bốn": 4, "năm": 5, "sáu": 6, "bảy": 7, "tám": 8, "chín": 9, "mười": 10}[re.findall(r"\b(hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\b", s, re.I)[0].lower()] or 3
                    pts = pts * k
            text = POINT.sub("", s).strip(" .;:")
        else:
            text = s.strip(" .;:")
        text = re.sub(r"\s+", " ", text)
        if text:
            criteria.append({"text": text, "points": pts})
    if not criteria:
        criteria = [{"text": rubric.strip(), "points": None}]
    n_none = sum(1 for c in criteria if c["points"] is None)
    if n_none:
        known = sum(c["points"] for c in criteria if c["points"] is not None)
        rest = max(10 - known, n_none) if known < 10 else n_none
        for c in criteria:
            if c["points"] is None:
                c["points"] = round(rest / n_none, 2)
    total = round(sum(c["points"] for c in criteria), 2)
    if pass_at is None:
        pass_at = round(total * 0.6, 2)
    return criteria, total, pass_at


NUM_RE = re.compile(r"(?<![\w.])-?\d+(?:[.,]\d+)?(?![\w])")


def numbers_in(text):
    text = re.sub(r"(?<!\d)(\d{1,3})((?: \d{3})+)(?!\d)", lambda m: m.group(1) + m.group(2).replace(" ", ""), text)
    out = []
    for m in NUM_RE.finditer(text):
        tok = m.group(0)
        # bỏ số điểm, số thứ tự bước, năm tháng kiểu (a)
        ctx = text[max(0, m.start() - 8): m.end() + 8]
        if re.search(r"điểm|Bước|trên\s*\d|chương|mục|bài|phần|giờ học", ctx, re.I):
            continue
        val = tok.replace(",", ".")
        if val in ("0", "1", "2", "3") and not re.search(r"[=:]\s*" + re.escape(tok), ctx):
            continue
        out.append(val)
    seen = []
    for v in out:
        if v not in seen:
            seen.append(v)
    return seen[:12]


def quoted_in(text):
    out = re.findall(r"[\"“']([^\"”']{2,40})[\"”']", text)
    out += re.findall(r"`([^`]{1,40})`", text)
    return list(dict.fromkeys(o.strip() for o in out))[:8]


STOP_VI = set("""cả của và là có được không cho với trong một các những bằng từ đến khi nào thì mà nên để sẽ đã đang về theo trên dưới
đúng sai đủ ít nhiều mỗi từng hai ba bốn năm sáu bảy tám chín mười điểm tối đa thiểu câu ý phần bài làm nếu ra vào lại còn chỉ như
hay hoặc vì sao gì ai cũng đều rất quá bị bởi do đây kia nó họ bạn mình giải thích nêu nhận xét trình bày kết quả đáp số dòng in
ghi kể tên liệt kê chọn viết tính so sánh đoạn dùng cách cần phải hơn tất sau trước này đó khác cùng lần ở lên xuống thêm bớt qua
có thể được là một và hoặc ít nhất đúng với cho thấy nêu được giải thích được trả về bao gồm gồm đủ cả ba bốn
điều kiện đạt khi tối đa mỗi ý đều đúng cho kết quả""".split())


def terms_for(text):
    """Cụm từ khoá: cặp âm tiết liền nhau trong cùng một vế (không vượt qua dấu câu), không thuộc STOP_VI,
    giữ dạng có dấu để hiện cho người học; cộng thêm định danh ASCII (tên hàm, thuật ngữ tiếng Anh)."""
    out, seen = [], set()
    for chunk in re.split(r"[,.;:()\[\]\"“”'/]+", text):
        toks = re.findall(r"[\wÀ-ỹ_]+(?:\.[\w]+)*", chunk)
        low = [t.lower() for t in toks]
        for i, t in enumerate(toks):
            n = bo_dau(t)
            if n.isdigit() or low[i] in STOP_VI:
                continue
            is_ident = re.fullmatch(r"[a-z_][a-z0-9_.]*", low[i]) and (len(t) >= 4 or "_" in t or "." in t)
            if is_ident and n not in seen:
                out.append({"k": n, "v": t}); seen.add(n)
                continue
            if i + 1 < len(toks) and low[i + 1] not in STOP_VI and not bo_dau(toks[i + 1]).isdigit() \
                    and not re.fullmatch(r"[a-z_][a-z0-9_.]*", low[i + 1]) and not re.fullmatch(r"[a-z_][a-z0-9_.]*", low[i]):
                key = n + " " + bo_dau(toks[i + 1])
                if key not in seen:
                    out.append({"k": key, "v": t + " " + toks[i + 1]}); seen.add(key)
    return out[:5]


def fns_in(prompt):
    names = re.findall(r"\b([a-z_][a-z0-9_]{2,})\(", prompt)
    names += re.findall(r"\b(?:lớp|class)\s+([A-Z][A-Za-z0-9_]+)", prompt)
    skip = {"print", "input", "range", "len", "int", "float", "str", "list", "dict", "set", "type", "round", "abs", "open", "sum", "max", "min", "sorted", "enumerate", "zip", "map", "filter", "isinstance"}
    return [n for n in dict.fromkeys(names) if n not in skip][:6]


def main():
    checks = {}
    stats = {"exercises": 0, "criteria": 0, "with_values": 0, "with_fns": 0}
    for path in sorted((ROOT / "content" / "modules").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for les in data["lessons"]:
            for ex in les["exercises"]:
                criteria, total, pass_at = parse_rubric(ex["rubric"], ex["prompt"])
                result_like = re.compile(r"kết quả|đáp số|in đúng|giá trị|dòng in|đúng với|bằng|trả về|in ra", re.I)
                for c in criteria:
                    neg = re.match(r"^(Không|Chưa|Tránh)\b", c["text"])
                    c["terms"] = [] if neg else terms_for(c["text"])
                    c["numbers"] = [] if neg else (numbers_in(c["text"]) if result_like.search(c["text"]) or ex["type"] != "ly_thuyet" else [])
                    c["manual"] = bool(neg) or (not c["terms"] and not c["numbers"])
                values = []
                if ex["type"] in ("tinh_toan", "code") or any(result_like.search(c["text"]) for c in criteria):
                    values = numbers_in(ex["solution"])
                quoted = quoted_in(ex["solution"]) if ex["type"] == "code" else []
                fns = fns_in(ex["prompt"]) if ex["type"] == "code" else []
                checks[ex["id"]] = {
                    "type": ex["type"], "criteria": criteria, "total": total, "pass": pass_at,
                    "values": values, "quoted": quoted, "fns": fns,
                }
                stats["exercises"] += 1
                stats["criteria"] += len(criteria)
                stats["with_values"] += bool(values)
                stats["with_fns"] += bool(fns)
    OUT.write_text(json.dumps({"note": "Dữ liệu chấm bằng mã, sinh từ rubric và lời giải bởi tools/build_checks.py; chấm hình thức, không hiểu nghĩa.", "checks": checks}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(stats)


if __name__ == "__main__":
    main()
