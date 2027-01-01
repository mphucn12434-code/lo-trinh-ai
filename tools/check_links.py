"""Kiểm tra mọi link và mọi video YouTube trong content/ bằng yêu cầu HTTP.

Chạy trên máy có mạng mở (workspace đám mây của phiên soạn bài chặn các tên miền ngoài
GitHub và kho gói; ở đó dùng GitHub Actions: .github/workflows/check_links.yml).

Kiểm gì:
- Mọi url trong content/modules/*.json (primary_source, further_reading, source_exercises),
  content/contests.json (channels) và content/guide.json (nếu có url).
- Mọi youtube_id: mở trang nhúng https://www.youtube.com/embed/<id> và đọc playabilityStatus.
  Video không cho nhúng (chủ video tắt "Playback on other websites") hoặc đã bị xoá sẽ được báo.

Dùng: python3 tools/check_links.py                 # báo cáo ra màn hình + research/link_check.json
      python3 tools/check_links.py --update        # link lỗi: verified=false và ghi lý do vào note
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9,vi;q=0.8",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}
REPORT = ROOT / "research" / "link_check.json"


def fetch(url, method="GET", timeout=25):
    req = urllib.request.Request(url, headers=UA, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read(400_000) if method == "GET" else b""
        return resp.status, resp.geturl(), body


def probe(url):
    """(ok, chi tiết). HEAD trước, GET khi HEAD bị từ chối; thử lại một lần khi lỗi mạng."""
    last = "không mở được"
    for attempt in range(2):
        for method in ("HEAD", "GET"):
            try:
                status, final, _ = fetch(url, method)
                return True, f"HTTP {status}" + (f" -> {final}" if final.rstrip("/") != url.rstrip("/") else "")
            except urllib.error.HTTPError as exc:
                if method == "HEAD" and exc.code in (403, 405, 501, 429):
                    continue
                if exc.code == 429 and attempt == 0:
                    last = "HTTP 429"
                    break
                return False, f"HTTP {exc.code}"
            except Exception as exc:  # lỗi mạng, DNS, TLS
                last = type(exc).__name__
                if method == "HEAD":
                    continue
        time.sleep(3)
    return False, last


def probe_youtube(vid):
    """(ok, chi tiết) cho trang nhúng. Đọc playabilityStatus trong HTML của trình phát."""
    url = f"https://www.youtube.com/embed/{vid}"
    try:
        status, _, body = fetch(url)
    except urllib.error.HTTPError as exc:
        return False, f"embed HTTP {exc.code}"
    except Exception as exc:
        return False, type(exc).__name__
    html = body.decode("utf-8", "replace")
    m = re.search(r'"playabilityStatus"\s*:\s*\{(.{0,600}?)\}', html)
    if not m:
        # Không thấy trạng thái: không khẳng định được; kiểm thêm bằng oEmbed.
        try:
            fetch(f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json")
            return True, "oEmbed OK, không đọc được playabilityStatus"
        except Exception as exc:
            return False, f"không đọc được playabilityStatus, oEmbed {type(exc).__name__}"
    blob = m.group(1)
    st = re.search(r'"status"\s*:\s*"([A-Z_]+)"', blob)
    reason = re.search(r'"reason"\s*:\s*"([^"]*)"', blob)
    st = st.group(1) if st else "?"
    if st == "OK":
        return True, "embed OK"
    return False, f"embed {st}: {reason.group(1) if reason else ''}".strip()


def main():
    update = "--update" in sys.argv
    cache, ycache = {}, {}
    bad = 0
    rows = []

    def check(where, kind, obj, url):
        nonlocal bad
        if url not in cache:
            cache[url] = probe(url)
        ok, detail = cache[url]
        rows.append({"where": where, "kind": kind, "url": url, "ok": ok, "detail": detail})
        if ok:
            return
        bad += 1
        print(f"{where} {kind}: {detail} {url}")
        if update and obj is not None and obj.get("verified"):
            obj["verified"] = False
            if "note" in obj:
                obj["note"] = (obj["note"] + " " if obj["note"] else "") + f"Script kiểm tra link báo {detail}."
            return True
        return False

    for path in sorted((ROOT / "content" / "modules").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        changed = False
        for les in data["lessons"]:
            ps = les["primary_source"]
            targets = [("primary_source", ps)]
            targets += [("further_reading", f) for f in les["further_reading"]]
            targets += [("source_exercises", s) for s in les["source_exercises"]]
            for kind, obj in targets:
                if check(les["id"], kind, obj, obj["url"]):
                    changed = True
            vid = ps.get("youtube_id")
            if vid:
                if vid not in ycache:
                    ycache[vid] = probe_youtube(vid)
                ok, detail = ycache[vid]
                rows.append({"where": les["id"], "kind": "youtube", "url": vid, "ok": ok, "detail": detail})
                if not ok:
                    bad += 1
                    print(f"{les['id']} youtube {vid}: {detail}")
        if changed:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("đã cập nhật", path.name)

    cpath = ROOT / "content" / "contests.json"
    if cpath.exists():
        cdata = json.loads(cpath.read_text(encoding="utf-8"))
        changed = False
        for c in cdata.get("contests", []):
            for ch in c.get("channels", []):
                if check(f"cuoc-thi/{c['id']}", "channel", ch, ch["url"]):
                    changed = True
        if changed:
            cpath.write_text(json.dumps(cdata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("đã cập nhật contests.json")

    gpath = ROOT / "content" / "guide.json"
    if gpath.exists():
        for url in sorted(set(re.findall(r'https?://[^\s"<>)\]]+', gpath.read_text(encoding="utf-8")))):
            check("huong-dan", "url", None, url)

    n_bad_links = sum(1 for ok, _ in cache.values() if not ok)
    n_bad_videos = sum(1 for ok, _ in ycache.values() if not ok)
    summary = {
        "checked_on": date.today().isoformat(),
        "links": len(cache), "bad_links": n_bad_links,
        "videos": len(ycache), "bad_videos": n_bad_videos,
        "bad_uses": bad,
    }
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(cache)} link khác nhau, {n_bad_links} link lỗi; {len(ycache)} video, {n_bad_videos} video không nhúng được; {bad} chỗ lỗi")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
