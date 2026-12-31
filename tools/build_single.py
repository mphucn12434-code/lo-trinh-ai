"""Gom cả website và dữ liệu thành MỘT file HTML mở được bằng cách bấm đúp, không cần máy chủ.

Dùng để xem nhanh trên bất kỳ máy nào (kể cả máy tính bảng). File này nhúng CSS, font,
JavaScript, index.json, các module đã soạn và mã lời giải. Đăng nhập (Google hoặc email) chỉ chạy khi
file được mở qua địa chỉ web (GitHub Pages, http://localhost); mở thẳng từ ổ đĩa thì tiến độ lưu trên trình duyệt.

Dùng: python3 tools/build_single.py   ->  dist/lo-trinh-ai-mot-file.html
"""
import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "dist" / "lo-trinh-ai-mot-file.html"


def wrap(name, src, prefix=""):
    exports = re.findall(r"^export (?:async )?(?:function|const|let|class) (\w+)", src, flags=re.M)
    body = re.sub(r"^import .*?;[ \t]*$", "", src, flags=re.M)
    body = re.sub(r"^export ", "", body, flags=re.M)
    return f"const {name} = (() => {{\n{prefix}{body}\nreturn {{ {', '.join(exports)} }};\n}})();\n"


def main():
    embed = {"index.json": (ROOT / "content/index.json").read_text(encoding="utf-8")}
    for path in sorted((ROOT / "content/modules").glob("*.json")):
        embed[f"modules/{path.name}"] = path.read_text(encoding="utf-8")
    for name in ("contests.json", "guide.json"):
        if (ROOT / "content" / name).exists():
            embed[name] = (ROOT / "content" / name).read_text(encoding="utf-8")
    for path in sorted((ROOT / "content/solutions").glob("*/e*")):
        if path.suffix in (".py", ".sh"):
            embed[f"solutions/{path.parent.name}/{path.name}"] = path.read_text(encoding="utf-8")

    css = (SITE / "css/site.css").read_text(encoding="utf-8")

    def font_uri(match):
        data = (SITE / "fonts" / match.group(1)).read_bytes()
        return 'url("data:font/woff2;base64,' + base64.b64encode(data).decode("ascii") + '")'

    css = re.sub(r'url\("\.\./fonts/([^"]+)"\)', font_uri, css)

    read = lambda rel: (SITE / "js" / rel).read_text(encoding="utf-8")
    shim = (
        "const EMBED = " + json.dumps(embed, ensure_ascii=False).replace("</", "<\\/") + ";\n"
        "const __fetch = (url) => { const key = String(url).replace(/^content\\//, '');\n"
        "  return Promise.resolve(key in EMBED ? new Response(EMBED[key], { status: 200 }) : new Response('', { status: 404 })); };\n"
    )
    bundle = (
        shim
        + wrap("store", read("store.js"))
        + wrap("cloud", read("cloud.js"), prefix="const fileConfig = null;\n")
        + wrap("data", read("data.js").replace("fetch(", "__fetch("))
        + wrap("matKhau", read("mat-khau.js"))
        + "(() => {\nconst { getIndex, getModule, getSolutionCode, getExtra } = data;\n"
        + "const { moHopEmail, xuLyLinkDatLai } = matKhau;\n"
        + re.sub(r"^import .*?;[ \t]*$", "", read("app.js"), flags=re.M)
        + "\n})();\n"
    )

    html = (SITE / "index.html").read_text(encoding="utf-8")
    html = re.sub(r'\s*<link rel="preload"[^>]*>', "", html)
    html = html.replace('<meta name="content-base" content="../content/">', '<meta name="content-base" content="content/">')
    html = html.replace('<link rel="stylesheet" href="css/site.css">', "<style>\n" + css + "\n</style>")
    html = html.replace('<script type="module" src="js/app.js"></script>', "<script>\n" + bundle.replace("</script", "<\\/script") + "</script>")
    assert "js/app.js" not in html and "css/site.css" not in html and "../fonts/" not in html
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {OUT.stat().st_size / 1024:.0f} KB, nhúng {len(embed)} file dữ liệu")


if __name__ == "__main__":
    main()
