import streamlit as st
from auth import is_logged_in, logout
from db import supabase

# ---------- PAGE PROTECTION ----------
if not is_logged_in() or st.session_state["role"] != "admin":
    st.error("Unauthorized access")
    st.stop()

# ---------- PAGE HEADER ----------
st.title("Admin Dashboard")
st.caption("Founder Control Panel")

# ---------- LOGOUT ----------
if st.button("Logout"):
    logout()
    st.rerun()

st.divider()

# ---------- TABS ----------
tab1, tab2, tab3, tab4 = st.tabs([
    "Create Users",
    "Branches",
    "Batches",
    "Assignments"
])

# ======================================================
# TAB 1 — CREATE USERS
# ======================================================
with tab1:
    st.subheader("Create User")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["coach", "student", "parent"])

    if st.button("Create User"):
        if name and email and password:
            supabase.table("users").insert({
                "name": name,
                "email": email,
                "password": password,
                "role": role,
                "active": True
            }).execute()
            st.success(f"{role.capitalize()} created successfully")
        else:
            st.error("Please fill all fields")

# ======================================================
# TAB 2 — BRANCHES
# ======================================================
with tab2:
    st.subheader("Create Branch")

    branch_name = st.text_input("Branch Name")
    location = st.text_input("Location")

    if st.button("Add Branch"):
        if branch_name:
            supabase.table("branches").insert({
                "name": branch_name,
                "location": location
            }).execute()
            st.success("Branch created successfully")
        else:
            st.error("Branch name is required")

    st.divider()

    st.subheader("Existing Branches")
    branches = supabase.table("branches").select("*").execute().data
    if branches:
        st.table(branches)
    else:
        st.info("No branches created yet")

# ======================================================
# TAB 3 — BATCHES
# ======================================================
with tab3:
    st.subheader("Create Batch")

    branches = supabase.table("branches").select("*").execute().data
    coaches = supabase.table("users").select("*").eq("role", "coach").execute().data

    if not branches or not coaches:
        st.warning("Please create branches and coaches first")
    else:
        branch_map = {b["name"]: b["id"] for b in branches}
        coach_map = {c["name"]: c["id"] for c in coaches}

        batch_name = st.text_input("Batch Name")
        branch = st.selectbox("Branch", list(branch_map.keys()))
        coach = st.selectbox("Coach", list(coach_map.keys()))

        if st.button("Create Batch"):
            if batch_name:
                supabase.table("batches").insert({
                    "name": batch_name,
                    "branch_id": branch_map[branch],
                    "coach_id": coach_map[coach]
                }).execute()
                st.success("Batch created successfully")
            else:
                st.error("Batch name required")

# ======================================================
# TAB 4 — ASSIGN STUDENTS TO BATCH
# ======================================================
with tab4:
    st.subheader("Assign Student to Batch")

    students = supabase.table("users").select("*").eq("role", "student").execute().data
    batches = supabase.table("batches").select("*").execute().data

    if not students or not batches:
        st.warning("Please create students and batches first")
    else:
        student_map = {s["name"]: s["id"] for s in students}
        batch_map = {b["name"]: b["id"] for b in batches}

        student = st.selectbox("Student", list(student_map.keys()))
        batch = st.selectbox("Batch", list(batch_map.keys()))

        if st.button("Assign Student"):
            supabase.table("student_batch").insert({
                "student_id": student_map[student],
                "batch_id": batch_map[batch]
            }).execute()
            st.success("Student assigned to batch successfully")
