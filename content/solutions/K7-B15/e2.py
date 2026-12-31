import hashlib
import os
import time
import httpx


class LLMClient:
    def __init__(self, url, bien_moi_truong="GEMINI_API_KEY", transport=None, backoff=0.01):
        khoa = os.environ.get(bien_moi_truong)
        if not khoa:
            raise ValueError(f"thiếu biến môi trường {bien_moi_truong}")
        self._khoa = khoa; self.url = url; self.cache = {}; self.backoff = backoff
        self.http = httpx.Client(transport=transport) if transport else httpx.Client()

    def __repr__(self):
        return f"LLMClient(url={self.url!r}, khoa='***')"

    def goi(self, prompt):
        k = hashlib.sha256(prompt.encode()).hexdigest()
        if k in self.cache:
            return self.cache[k]
        loi_cuoi = None
        for lan in range(3):
            r = self.http.post(self.url, headers={"x-goog-api-key": self._khoa}, json={"contents": [{"parts": [{"text": prompt}]}]})
            if r.status_code == 200:
                van_ban = r.json()["candidates"][0]["content"]["parts"][0]["text"]; self.cache[k] = van_ban; return van_ban
            loi_cuoi = f"HTTP {r.status_code}"
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(self.backoff * 2 ** lan); continue
            break
        raise RuntimeError(f"gọi API thất bại: {loi_cuoi}")


if __name__ == "__main__":
    dem = {"n": 0}
    def may_chu(req):
        dem["n"] += 1
        assert req.headers["x-goog-api-key"] == "khoa-thu-123"
        if dem["n"] == 1:
            return httpx.Response(429, json={"error": "hết hạn mức"})
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": "Xin chào từ máy chủ giả"}]}}]})
    os.environ.pop("GEMINI_API_KEY", None)
    try:
        LLMClient("https://thu.local/v1/generate"); raise AssertionError
    except ValueError as e:
        assert "GEMINI_API_KEY" in str(e)
    os.environ["GEMINI_API_KEY"] = "khoa-thu-123"
    c = LLMClient("https://thu.local/v1/generate", transport=httpx.MockTransport(may_chu))
    assert c.goi("chào") == "Xin chào từ máy chủ giả" and dem["n"] == 2
    assert c.goi("chào") == "Xin chào từ máy chủ giả" and dem["n"] == 2
    assert "khoa-thu-123" not in repr(c)
    def luon_loi(req): return httpx.Response(500, text="lỗi máy chủ")
    c2 = LLMClient("https://thu.local/v1/generate", transport=httpx.MockTransport(luon_loi))
    try:
        c2.goi("x"); raise AssertionError
    except RuntimeError as e:
        assert "khoa-thu-123" not in str(e) and "500" in str(e)
    print("OK")
