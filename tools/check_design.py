"""Kiểm tra tĩnh các nguyên tắc giao diện trong BUILD_BRIEF.md trên site/css/site.css.

Dùng: python3 tools/check_design.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
css = (ROOT / "site" / "css" / "site.css").read_text(encoding="utf-8")
body = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

root_block = re.search(r":root\s*\{(.*?)\}", body, flags=re.S).group(1)
outside = body.replace(root_block, "")

problems = []


def rule(ok, message):
    if not ok:
        problems.append(message)


rule(not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|oklch\(", outside), "có literal màu ngoài khối token :root")
rule(not re.search(r"oklch\(\s*(100%|0%)\s", root_block), "có trắng hoặc đen tuyệt đối trong token")
rule(not re.search(r"oklch\([^)]*\s0\s+\d", root_block), "có neutral C = 0 trong token")
rule("gradient(" not in body, "có gradient")
rule("box-shadow" not in body and "text-shadow" not in body, "có bóng đổ")
rule("backdrop-filter" not in body and "blur(" not in body, "có blur hoặc glassmorphism")
rule(not re.search(r"transition\s*:\s*all", body), "có transition: all")
rule(not re.search(r"text-transform\s*:\s*uppercase", body), "có nhãn chữ hoa")
rule(not re.search(r"letter-spacing\s*:\s*0\.\d*[1-9]", body), "có chữ giãn (letter-spacing dương)")
rule(not re.search(r"font-style\s*:\s*italic", body), "có chữ nghiêng")
rule("prefers-reduced-motion" in body, "thiếu prefers-reduced-motion")
rule(":focus-visible" in body, "thiếu :focus-visible")
rule("font-synthesis: none" in body, "thiếu font-synthesis: none")
rule("overflow-x: clip" in body, "thiếu overflow-x: clip")
rule("::selection" in body and "caret-color" in body and "scrollbar-color" in body, "chưa tô selection, caret, scrollbar theo bảng màu")

families = set(re.findall(r'font-family:\s*"([^"]+)"', body))
rule(families == {"Archivo Variable", "Literata Variable", "JetBrains Mono"}, f"họ font khai báo khác dự kiến: {sorted(families)}")
weights = set(re.findall(r"font-weight:\s*(\d{3})\s*;", outside))
rule(weights <= {"400", "600"}, f"độ đậm dùng ngoài 400/600: {sorted(weights)}")
for family in ("archivo", "literata", "jetbrains-mono"):
    rule(any((ROOT / "site" / "fonts").glob(f"{family}-vietnamese-*.woff2")), f"thiếu file subset vietnamese của {family}")
durations = [float(x) for x in re.findall(r"(\d+)ms", body)]
rule(all(d <= 200 for d in durations), f"có chuyển động dài hơn 200ms: {durations}")
animated = re.findall(r"@keyframes\s+\w+\s*\{(.*?)\}\s*\}", body, flags=re.S)
for block in animated:
    props = set(re.findall(r"([a-z-]+)\s*:", block))
    rule(props <= {"opacity", "transform"}, f"keyframes animate thuộc tính ngoài opacity/transform: {sorted(props)}")
mark_uses = len(re.findall(r"var\(--color-mark\)", outside))

for p in problems:
    print("LỖI", p)
print(f"{len(problems)} lỗi; --color-mark được dùng ở {mark_uses} khai báo")
sys.exit(1 if problems else 0)
