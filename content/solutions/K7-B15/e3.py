import json
import os
import httpx
from pydantic import BaseModel, ValidationError


class LichHoc(BaseModel):
    mon: str
    gio: str
    phong: str


class LLMClient:
    def __init__(self, url, transport):
        self._khoa = os.environ["GEMINI_API_KEY"]; self.url = url; self.http = httpx.Client(transport=transport)

    def _post(self, body):
        r = self.http.post(self.url, headers={"x-goog-api-key": self._khoa}, json=body); r.raise_for_status(); return r.json()

    def goi_json(self, prompt, schema):
        body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseMimeType": "application/json", "responseSchema": schema.model_json_schema()}}
        for lan in range(2):
            van_ban = self._post(body)["candidates"][0]["content"]["parts"][0]["text"]
            try:
                return schema.model_validate_json(van_ban)
            except ValidationError:
                body["contents"].append({"role": "user", "parts": [{"text": "JSON không hợp lệ, trả lại đúng schema"}]})
        raise RuntimeError("không nhận được JSON hợp lệ sau 2 lần")

    def goi_voi_cong_cu(self, prompt, cong_cu, mo_ta):
        body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "tools": [{"functionDeclarations": mo_ta}]}
        for _ in range(3):
            part = self._post(body)["candidates"][0]["content"]["parts"][0]
            if "functionCall" in part:
                fc = part["functionCall"]; kq = cong_cu[fc["name"]](**fc["args"])
                body["contents"].append({"role": "model", "parts": [part]}); body["contents"].append({"role": "user", "parts": [{"functionResponse": {"name": fc["name"], "response": {"result": kq}}}]})
            else:
                return part["text"]
        raise RuntimeError("quá số lượt gọi hàm")


if __name__ == "__main__":
    os.environ["GEMINI_API_KEY"] = "khoa-thu"; trang_thai = {"json": 0}
    def may_chu(req):
        body = json.loads(req.content)
        if "generationConfig" in body:
            trang_thai["json"] += 1; text = '{"mon": "Giải tích 1", "gio": "07:00"' if trang_thai["json"] == 1 else '{"mon": "Giải tích 1", "gio": "07:00", "phong": "H1-301"}'
            return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": text}]}}]})
        da_co_kq = any("functionResponse" in p for c in body["contents"] for p in c["parts"])
        part = {"text": "Phòng H1-301 cách cổng 250 m."} if da_co_kq else {"functionCall": {"name": "khoang_cach_phong", "args": {"phong": "H1-301"}}}
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [part]}}]})
    c = LLMClient("https://thu.local/generate", httpx.MockTransport(may_chu))
    lich = c.goi_json("lịch 7 giờ của 71CSQT", LichHoc); assert lich == LichHoc(mon="Giải tích 1", gio="07:00", phong="H1-301") and trang_thai["json"] == 2
    mo_ta = [{"name": "khoang_cach_phong", "description": "khoảng cách từ cổng tới phòng (m)", "parameters": {"type": "object", "properties": {"phong": {"type": "string"}}, "required": ["phong"]}}]
    tl = c.goi_voi_cong_cu("phòng H1-301 cách cổng bao xa", {"khoang_cach_phong": lambda phong: 250}, mo_ta)
    assert tl == "Phòng H1-301 cách cổng 250 m."
    print("OK")
