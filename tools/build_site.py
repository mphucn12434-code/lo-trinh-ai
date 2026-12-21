"""Gom site tĩnh vào thư mục dist/ để chép lên bất kỳ máy chủ tĩnh nào.

dist/ gồm: nội dung thư mục site/, và content/ (index.json, modules/, solutions/).
Thẻ <meta name="content-base"> trong index.html được đổi từ ../content/ thành content/.
Script này không triển khai lên mạng.

Dùng: python3 tools/build_site.py
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "site", DIST)
    shutil.copytree(ROOT / "content", DIST / "content", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    index = DIST / "index.html"
    html = index.read_text(encoding="utf-8")
    old = '<meta name="content-base" content="../content/">'
    assert old in html, "không thấy thẻ content-base trong site/index.html"
    index.write_text(html.replace(old, '<meta name="content-base" content="content/">'), encoding="utf-8")
    files = [p for p in DIST.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    print(f"dist/: {len(files)} file, {size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
