import streamlit as st
import sqlite3
import pandas as pd

# =========================
# DATABASE CONNECTION
# =========================
conn = sqlite3.connect("iron_lady.db", check_same_thread=False)
cursor = conn.cursor()

# =========================
# CREATE TABLE
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS learner_leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    program TEXT,
    status TEXT
)
""")
conn.commit()

# =========================
# DATABASE FUNCTIONS
# =========================
def add_lead(name, email, phone, program, status):
    cursor.execute(
        "INSERT INTO learner_leads (name, email, phone, program, status) VALUES (?, ?, ?, ?, ?)",
        (name, email, phone, program, status)
    )
    conn.commit()

def update_lead_status(lead_id, new_status):
    cursor.execute(
        "UPDATE learner_leads SET status = ? WHERE id = ?",
        (new_status, lead_id)
    )
    conn.commit()

def delete_lead(lead_id):
    cursor.execute(
        "DELETE FROM learner_leads WHERE id = ?",
        (lead_id,)
    )
    conn.commit()

# =========================
# STREAMLIT UI
# =========================
st.title("Iron Lady – Internal Lead Management System")

# ---------- ADD LEAD ----------
st.subheader("➕ Add New Learner Lead")

name = st.text_input("Learner Name")
email = st.text_input("Email")
phone = st.text_input("Phone Number")
program = st.selectbox("Program", ["Data Analytics", "Python", "Full Stack", "AI / ML"])
status = st.selectbox("Lead Status", ["New", "Contacted", "Enrolled"])

if st.button("Add Lead"):
    if name and email and phone:
        add_lead(name, email, phone, program, status)
        st.success("Lead added successfully ✅")
    else:
        st.error("Please fill all required fields ❌")

# ---------- VIEW LEADS ----------
st.subheader("📋 All Learner Leads")

cursor.execute("SELECT * FROM learner_leads")
rows = cursor.fetchall()

if rows:
    df = pd.DataFrame(rows, columns=["ID", "Name", "Email", "Phone", "Program", "Status"])
    st.dataframe(df)
else:
    st.info("No learner leads found.")

# ---------- UPDATE LEAD ----------
st.subheader("✏️ Update Lead Status")

update_id = st.number_input("Enter Lead ID to Update", min_value=1)
new_status = st.selectbox("Select New Status", ["New", "Contacted", "Enrolled"], key="update_status")

if st.button("Update Status"):
    update_lead_status(update_id, new_status)
    st.success("Lead status updated successfully 🔄")

# ---------- DELETE LEAD ----------
st.subheader("🗑️ Delete Learner Lead")

delete_id = st.number_input("Enter Lead ID to Delete", min_value=1, key="delete_id")

if st.button("Delete Lead"):
    delete_lead(delete_id)
    st.warning("Lead deleted successfully ❌")
