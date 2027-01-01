"""Ghi bài chọn lọc (picks) vào source_exercises của module.

Dùng: python3 tools/authoring/picks.py <file picks.json>
File picks.json: {"K1-B01": {"<url hoặc title của mục>": [{"label": "...", "task": "..."}], ...}, ...}
Mỗi mục 1–5 bài; mô tả bằng lời của người soạn, không chép đề gốc.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def main(path):
    picks = json.loads(Path(path).read_text(encoding="utf-8"))
    touched = {}
    for lid, by_src in picks.items():
        mid = lid.split("-")[0]
        mp = ROOT / "content" / "modules" / f"{mid}.json"
        data = touched.get(mid) or json.loads(mp.read_text(encoding="utf-8"))
        touched[mid] = data
        les = next(l for l in data["lessons"] if l["id"] == lid)
        for key, items in by_src.items():
            hits = [s for s in les["source_exercises"] if s["url"] == key or s["title"] == key]
            if not hits:
                raise SystemExit(f"{lid}: không thấy mục nguồn {key}")
            for s in hits:
                s["picks"] = items
    for mid, data in touched.items():
        (ROOT / "content" / "modules" / f"{mid}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n = sum(1 for l in data["lessons"] for s in l["source_exercises"] if s.get("picks"))
        print(mid, "mục có picks:", n)


if __name__ == "__main__":
    main(sys.argv[1])
