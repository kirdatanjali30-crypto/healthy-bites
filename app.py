import streamlit as st
import sqlite3
import hashlib

st.set_page_config(
    page_title="Healthybites",
    page_icon="🍱"
)

def connect_db():
    return sqlite3.connect("healthybites.db")

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hash_password(password))
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def login(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hash_password(password))
    )

    result = cursor.fetchone()
    conn.close()
    return result is not None

st.title("🍱 Healthybites")
st.subheader("Healthy Food, Homemade Taste!")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    option = st.selectbox(
        "Select Option",
        ["Login", "Register"]
    )

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if option == "Register":
        if st.button("Create Account"):
            if username and password:
                if register(username, password):
          
