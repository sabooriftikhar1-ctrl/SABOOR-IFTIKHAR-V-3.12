import streamlit as st
import streamlit.components.v1 as components

# Page Config
st.set_page_config(page_title="Calculator Python version = 3.12", layout="centered")

st.title("Calculator Python version = 3.12")

# ------------------------
# Session State
# ------------------------
if "expression" not in st.session_state:
    st.session_state.expression = ""

# ------------------------
# Keyboard Support (JavaScript Injection)
# ------------------------
components.html(
    """
    <script>
    const doc = window.parent.document;
    doc.addEventListener('keydown', function(e) {
        let key = e.key;
        if (key === 'Enter') key = '=';
        if (key === 'Escape') key = 'C';
        if (key === 'Backspace') key = '⌫';

        const buttons = Array.from(doc.querySelectorAll('button'));
        const targetButton = buttons.find(btn => btn.innerText.trim() === key);

        if (targetButton) {
            targetButton.click();
        }
    });
    </script>
    """,
    height=0,
)

# ------------------------
# Display (The UI)
# ------------------------
st.text_input("Display", st.session_state.expression, disabled=True)


# ------------------------
# Button Click Handler
# ------------------------
def click(value):
    if value == "=":
        try:
            st.session_state.expression = str(eval(st.session_state.expression))
        except:
            st.session_state.expression = "Error"
    elif value == "C":
        st.session_state.expression = ""
    elif value == "⌫":
        st.session_state.expression = st.session_state.expression[:-1]
    else:
        st.session_state.expression += value

    st.rerun()


# ------------------------
# Button Layout
# Each entry is (display_label, actual_value)
# Unicode substitutes prevent Markdown rendering issues
# ------------------------
buttons = [
    [("7", "7"), ("8", "8"), ("9", "9"), ("\u00f7", "/")],
    [("4", "4"), ("5", "5"), ("6", "6"), ("\u00d7", "*")],
    [("1", "1"), ("2", "2"), ("3", "3"), ("\u2212", "-")],
    [("0", "0"), (".", "."), ("=", "="), ("\u002b", "+")],
    [("C", "C"), ("\u232b", "\u232b")],
]

for row in buttons:
    cols = st.columns(len(row))
    for i, (label, value) in enumerate(row):
        if cols[i].button(label, use_container_width=True):
            click(value)