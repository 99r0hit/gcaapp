import streamlit as st
from db import supabase

def login(email, password):
    res = supabase.table("users") \
        .select("*") \
        .eq("email", email) \
        .eq("password", password) \
        .eq("active", True) \
        .execute()

    if res.data:
        user = res.data[0]
        st.session_state["user"] = user
        st.session_state["role"] = user["role"]
        return True
    return False


def logout():
    st.session_state.clear()


def is_logged_in():
    return "user" in st.session_state
