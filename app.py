import streamlit as st
import re

st.title("한국어 띄어쓰기 교정기")

text = st.text_area("문장을 입력하세요")

def spacing_fix(text):
    # 조사 앞 띄어쓰기
    text = re.sub(r"([가-힣])(을|를|이|가|은|는|에|에서|으로|와|과)", r"\1 \2", text)

    # 숫자 + 단위
    text = re.sub(r"(\d+)(개|명|번)", r"\1 \2", text)

    # 한글 수 + 단위
    text = re.sub(r"(한|두|세|네)(개|명)", r"\1 \2", text)

    # 자주 쓰는 표현
    text = text.replace("먹고있", "먹고 있")
    text = text.replace("하고있", "하고 있")
    text = text.replace("할수", "할 수")
    text = text.replace("갈수", "갈 수")

    return text.strip()

if st.button("교정하기"):
    if text.strip() == "":
        st.warning("문장을 입력해주세요.")
    else:
        result = spacing_fix(text)
        st.subheader("교정 결과")
        st.success(result)