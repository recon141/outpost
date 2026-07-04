import streamlit as st

st.set_page_config(page_title="Stable Calculator", page_icon="🧮")

# ============================
# STATE INIT
# ============================
if "expression" not in st.session_state:
    st.session_state.expression = ""

if "result" not in st.session_state:
    st.session_state.result = None

if "locked" not in st.session_state:
    st.session_state.locked = False

if "input_buffer" not in st.session_state:
    st.session_state.input_buffer = None


# ============================
# CORE LOGIC
# ============================
def safe_calc(expr):
    try:
        res = eval(expr)
        if res == 0:
            return "계산 불가"
        return res
    except:
        return "계산 불가"


def add_number(n):
    if st.session_state.locked:
        return
    st.session_state.expression += str(n)


def add_operator(op):
    if st.session_state.locked:
        return
    if st.session_state.expression == "":
        return
    st.session_state.expression += op


def calculate():
    if st.session_state.expression == "":
        return
    st.session_state.result = safe_calc(st.session_state.expression)
    st.session_state.locked = True


def reset():
    st.session_state.expression = ""
    st.session_state.result = None
    st.session_state.locked = False


def continue_calc():
    if st.session_state.result != "계산 불가":
        st.session_state.expression = str(st.session_state.result)
    else:
        st.session_state.expression = ""
    st.session_state.result = None
    st.session_state.locked = False


# ============================
# BUFFER HANDLER (핵심 수정 포인트)
# ============================
def handle_input():
    val = st.session_state.input_buffer
    if val is None:
        return

    if val.isdigit():
        add_number(val)
    else:
        add_operator(val)

    st.session_state.input_buffer = None


# ============================
# BUTTON PRESS WRAPPER
# ============================
def press(val):
    st.session_state.input_buffer = val


# ============================
# UI STYLE
# ============================
st.markdown("""
<style>
body { background-color: black; }
button {
    border-radius: 50% !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🧮 Stable Calculator")

# ============================
# DISPLAY
# ============================
col1, col2 = st.columns(2)

with col1:
    st.subheader("입력")
    st.write(st.session_state.expression)

with col2:
    st.subheader("결과")
    st.write(st.session_state.result)


st.markdown("---")

# ============================
# NUMPAD (개선됨)
# ============================
colA, colB, colC, colD = st.columns(4)

with colA:
    if st.button("1"): press("1")
    if st.button("4"): press("4")
    if st.button("7"): press("7")

with colB:
    if st.button("2"): press("2")
    if st.button("5"): press("5")
    if st.button("8"): press("8")
    if st.button("0"): press("0")

with colC:
    if st.button("3"): press("3")
    if st.button("6"): press("6")
    if st.button("9"): press("9")

with colD:
    pass


st.markdown("---")

# ============================
# OPERATORS
# ============================
c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("+"): press("+")

with c2:
    if st.button("-"): press("-")

with c3:
    if st.button("*"): press("*")

with c4:
    if st.button("/"): press("/")


st.markdown("---")

# ============================
# SPECIAL BUTTONS
# ============================
c1, c2, c3 = st.columns(3)

with c1:
    if st.button("(-)"): press("-")

with c2:
    if st.button("DEL"):
        reset()

with c3:
    if st.button("="):
        calculate()

# ============================
# RESULT LOCK FLOW
# ============================
if st.session_state.locked:
    st.markdown("---")
    st.success("계산 완료")

    if st.button("➡ 계속 계산"):
        continue_calc()

# ============================
# 🔥 IMPORTANT: BUFFER 처리 (이게 핵심)
# ============================
handle_input()
