import streamlit as st
from auth import login, is_logged_in

st.set_page_config(page_title="GCA", layout="wide")

if not is_logged_in():
    st.title("GCA Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if login(email, password):
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Invalid credentials")

else:
    role = st.session_state["role"]

    if role == "admin":
        st.switch_page("pages/admin.py")
    elif role == "coach":
        st.switch_page("pages/coach.py")
    elif role == "student":
        st.switch_page("pages/student.py")
    elif role == "parent":
        st.switch_page("pages/parent.py")
