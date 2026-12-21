"""Kiểm tra mọi link trong content/modules/*.json bằng yêu cầu HTTP.

Chạy trên máy có mạng mở (workspace đám mây của phiên soạn bài chặn các tên miền ngoài
GitHub và kho gói, nên ở đó link được mở bằng công cụ đọc web thay cho script này).

Dùng: python3 tools/check_links.py            # chỉ báo cáo
      python3 tools/check_links.py --update   # link lỗi: đặt verified=false và ghi lý do vào note
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (link check for a personal study site)"}


def probe(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=20) as resp:
                return True, f"HTTP {resp.status}"
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405, 501):
                continue
            return False, f"HTTP {exc.code}"
        except Exception as exc:  # lỗi mạng, DNS, TLS
            if method == "HEAD":
                continue
            return False, type(exc).__name__
    return False, "không mở được"


def main():
    update = "--update" in sys.argv
    cache = {}
    bad = 0
    for path in sorted((ROOT / "content" / "modules").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        changed = False
        for les in data["lessons"]:
            targets = [("primary_source", les["primary_source"])]
            targets += [("further_reading", f) for f in les["further_reading"]]
            targets += [("source_exercises", s) for s in les["source_exercises"]]
            for kind, obj in targets:
                url = obj["url"]
                if url not in cache:
                    cache[url] = probe(url)
                ok, detail = cache[url]
                if ok:
                    continue
                bad += 1
                print(f"{les['id']} {kind}: {detail} {url}")
                if update and "verified" in obj and obj["verified"]:
                    obj["verified"] = False
                    if "note" in obj:
                        obj["note"] = (obj["note"] + " " if obj["note"] else "") + f"Script kiểm tra link báo {detail}."
                    changed = True
        if changed:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("đã cập nhật", path.name)
    print(f"{len(cache)} link khác nhau, {sum(1 for ok, _ in cache.values() if not ok)} link lỗi, {bad} chỗ dùng link lỗi")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
