import streamlit as st

st.set_page_config(page_title="Custom Calculator", page_icon="🧮")

# -----------------------------
# 상태 초기화
# -----------------------------
if "expression" not in st.session_state:
    st.session_state.expression = ""

if "result" not in st.session_state:
    st.session_state.result = None

if "locked" not in st.session_state:
    st.session_state.locked = False


# -----------------------------
# 계산 함수
# -----------------------------
def safe_calc(expr):
    try:
        result = eval(expr)

        if result == 0:
            return "계산 불가"

        return result
    except:
        return "계산 불가"


def add(val):
    if st.session_state.locked:
        return

    st.session_state.expression += str(val)


def set_op(op):
    if st.session_state.locked:
        return

    if st.session_state.expression == "":
        return

    st.session_state.expression += op


def calculate():
    if st.session_state.expression == "":
        return

    res = safe_calc(st.session_state.expression)

    st.session_state.result = res
    st.session_state.locked = True


def reset():
    st.session_state.expression = ""
    st.session_state.result = None
    st.session_state.locked = False


def unlock_continue():
    # 결과를 다음 연산 시작값으로 사용
    if st.session_state.result != "계산 불가":
        st.session_state.expression = str(st.session_state.result)
    else:
        st.session_state.expression = ""

    st.session_state.result = None
    st.session_state.locked = False


# -----------------------------
# UI
# -----------------------------
st.markdown(
    """
    <style>
    body {background-color: black;}
    .big-text {font-size: 32px; color: white;}
    .result-text {font-size: 28px; color: #00ffcc;}
    button {border-radius: 50% !important;}
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🧮 Custom Calculator")

# -----------------------------
# 표시 영역 (좌: 입력 / 우: 결과)
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("입력")
    st.write(st.session_state.expression)

with col2:
    st.subheader("결과")
    st.write(st.session_state.result)


st.markdown("---")


# -----------------------------
# 숫자 버튼 (배치 규칙 반영)
# -----------------------------
colA, colB, colC, colD = st.columns(4)

with colA:
    if st.button("1"): add("1")
    if st.button("4"): add("4")
    if st.button("7"): add("7")

with colB:
    if st.button("2"): add("2")
    if st.button("5"): add("5")
    if st.button("8"): add("8")
    if st.button("0"): add("0")

with colC:
    if st.button("3"): add("3")
    if st.button("6"): add("6")
    if st.button("9"): add("9")

with colD:
    pass


st.markdown("---")


# -----------------------------
# 연산 버튼 (노랑)
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("+"):
        set_op("+")

with col2:
    if st.button("-"):
        set_op("-")

with col3:
    if st.button("*"):
        set_op("*")

with col4:
    if st.button("/"):
        set_op("/")


st.markdown("---")


# -----------------------------
# 특수 버튼
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("(-)"):
        add("-")

with col2:
    if st.button("DEL", type="primary"):
        reset()

with col3:
    if st.button("="):
        calculate()


# -----------------------------
# 결과 후 상태 처리
# -----------------------------
if st.session_state.locked:
    st.markdown("---")
    st.success("결과 생성 완료")

    if st.button("➡ 계속 계산하기"):
        unlock_continue()
