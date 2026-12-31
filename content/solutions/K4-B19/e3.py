import tempfile
from pathlib import Path
from streamlit.testing.v1 import AppTest

TONG_QUAN = """
import streamlit as st
st.title("Tổng quan")
st.metric("Số bài nộp", len(st.session_state.get("bai_nop", [])))
"""
NOP_BAI = """
import streamlit as st
st.title("Nộp bài")
st.session_state.setdefault("bai_nop", [])
tieu_de = st.text_input("Tiêu đề")
diem = st.number_input("Điểm tự đánh giá", 0.0, 10.0, 7.0)
if st.button("Nộp"):
    if not tieu_de.strip():
        st.error("Tiêu đề không được rỗng")
    else:
        st.session_state["bai_nop"].append({"tieu_de": tieu_de.strip(), "diem": diem})
        st.success("Đã nộp")
st.write(f"Đã có {len(st.session_state['bai_nop'])} bài")
"""
DAU_VAO = """
import streamlit as st
trang = st.navigation([st.Page("tong_quan.py", title="Tổng quan"), st.Page("nop_bai.py", title="Nộp bài", default=True)])
trang.run()
"""

if __name__ == "__main__":
    tm = Path(tempfile.mkdtemp())
    (tm / "tong_quan.py").write_text(TONG_QUAN, encoding="utf-8")
    (tm / "nop_bai.py").write_text(NOP_BAI, encoding="utf-8")
    (tm / "streamlit_app.py").write_text(DAU_VAO, encoding="utf-8")
    at = AppTest.from_file(str(tm / "streamlit_app.py")).run()
    assert not at.exception and at.title[0].value == "Nộp bài"
    at.button[0].click().run()
    assert at.error and "rỗng" in at.error[0].value and at.session_state["bai_nop"] == []
    at.text_input[0].input("Bản demo 1").run()
    at.number_input[0].set_value(8.5).run()
    at.button[0].click().run()
    assert at.session_state["bai_nop"] == [{"tieu_de": "Bản demo 1", "diem": 8.5}] and at.success
    print("OK")
