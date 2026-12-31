from streamlit.testing.v1 import AppTest

APP = """
import pandas as pd
import streamlit as st

@st.cache_data
def tai_du_lieu():
    return pd.DataFrame({
        "ten": ["An", "Bình", "Chi", "Dũng", "Em", "Giang"],
        "mon": ["GT1", "GT1", "GT1", "VL1", "VL1", "VL1"],
        "diem": [8.5, 6.0, 4.5, 9.0, 7.0, 5.5]})

st.title("Bảng điểm")
df = tai_du_lieu()
mon = st.selectbox("Môn", sorted(df["mon"].unique()))
nguong = st.slider("Điểm tối thiểu", 0.0, 10.0, 5.0, 0.5)
loc = df[(df["mon"] == mon) & (df["diem"] >= nguong)]
st.metric("Số sinh viên đạt", len(loc))
st.dataframe(loc)
if "luot_xem" not in st.session_state:
    st.session_state["luot_xem"] = 0
if st.button("Thêm lượt xem"):
    st.session_state["luot_xem"] += 1
st.caption(f"Lượt xem: {st.session_state['luot_xem']}")
"""

if __name__ == "__main__":
    at = AppTest.from_string(APP).run()
    assert not at.exception
    assert at.selectbox[0].value == "GT1" and at.metric[0].value == "2"
    at.slider[0].set_value(8.0).run()
    assert at.metric[0].value == "1"
    at.selectbox[0].select("VL1").run()
    assert at.metric[0].value == "1" and at.dataframe[0].value.iloc[0]["ten"] == "Dũng"
    at.button[0].click().run(); at.button[0].click().run()
    assert at.session_state["luot_xem"] == 2 and "Lượt xem: 2" in at.caption[0].value
    print("OK")
