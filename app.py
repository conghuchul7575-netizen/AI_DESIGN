import streamlit as st

st.set_page_config(
    page_title="AI 디자인 플랫폼",
    layout="wide"
)

st.markdown("""
<style>

div.stButton > button {
    width: 100%;
    height: 45px;
}

</style>
""", unsafe_allow_html=True)

st.image("images/logo.png", width=200)

topic = st.text_input("주제")

st.subheader("1. 스타일 선택")

if "style" not in st.session_state:
    st.session_state.style = None

styles = [
    ("H-01 철학 다큐", "images/철학.jpg"),
    ("H-02 전쟁 다큐", "images/전쟁.jpg"),
    ("H-03 고대 역사", "images/고대.jpg"),
    ("H-04 인간 심리", "images/인간.jpg"),
    ("H-05 명상 다큐", "images/명상.jpg"),
    ("H-06 왕의 연설", "images/왕의.jpg"),
    ("H-07 다크 인문학", "images/다크.jpg"),
    ("H-08 영웅 서사", "images/영웅.jpg"),
    ("H-09 법률", "images/법률.jpg"),
    ("H-10 금융 블루톤", "images/금융.jpg"),
]

cols = st.columns(5)

for i, (style_name, image_path) in enumerate(styles):
    with cols[i % 5]:
        st.image(image_path, use_container_width=True)

        if st.button(style_name, key=f"style_{i}"):
            st.session_state.style = style_name

if st.session_state.style is None:
    st.warning("스타일을 선택해주세요.")
    st.stop()

st.success(f"선택된 스타일: {st.session_state.style}")

st.divider()

layout = st.selectbox(
    "2. 레이아웃 선택",
    [
        "L-01 좌측 텍스트 + 우측 인물",
        "L-02 우측 텍스트 + 좌측 인물",
        "L-03 중앙 인물"
    ]
)

mood = st.selectbox(
    "3. 분위기 선택",
    [
        "MO-03 어두운 분위기",
        "MO-04 웅장함",
        "MO-05 따뜻한 감성"
    ]
)

st.divider()

if st.button("최종 코드 생성"):
    if topic.strip() == "":
        st.error("주제를 입력해주세요.")
    else:
        result = f"{topic} + {st.session_state.style} + {layout} + {mood}"
        st.success(result)