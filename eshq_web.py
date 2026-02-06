import streamlit as st
import time
import random

st.set_page_config(page_title="💌 Valentine")

st.title("عشق من میشی؟ 💖")

if "start" not in st.session_state:
    st.session_state.start = False
    st.session_state.start_time = None
    st.session_state.show_cat = False

col1, col2 = st.columns(2)

with col1:
    if st.button("آره ❤️"):
        st.success("😍 قول میدم بهترین عشقت باشم!")
        st.session_state.start = False
        st.session_state.show_cat = False

with col2:
    if st.button("نه 💔"):
        if not st.session_state.start:
            st.session_state.start = True
            st.session_state.start_time = time.time()

        st.warning(random.choice([
            "نه؟ مطمئنی؟ 😏",
            "بیا دوباره فکر کن 😌",
            "اوه اوه… 😼"
        ]))

# بعد از ۱۰ ثانیه
if st.session_state.start:
    if time.time() - st.session_state.start_time > 10:
        st.session_state.show_cat = True

if st.session_state.show_cat:
    st.image("7.jpeg")
    st.error("چجوری دلت میاد عشق من نباشی 😿💔")
