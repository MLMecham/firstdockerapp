import streamlit as st
from functions.login import check_login, create_user, username_exists

# Page title
st.title("Login / Create Account")

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None
if "show_signup" not in st.session_state:
    st.session_state.show_signup = False

# ----------------------
# Sign-out / welcome
# ----------------------
if st.session_state.logged_in:
    st.write(f"Welcome, {st.session_state.username}!")
    if st.button("Sign Out"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.success("You have been signed out.")

# ----------------------
# Login / Signup forms
# ----------------------
if not st.session_state.logged_in:
    if st.session_state.show_signup:
        st.subheader("Create Account")
        new_username = st.text_input("Username", key="signup_username")
        new_password = st.text_input("Password", type="password", key="signup_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="signup_confirm")
        email = st.text_input("Email", key="signup_email")

        if st.button("Sign Up"):
            if username_exists(new_username):
                st.error("Username already exists!")
            elif new_password != confirm_password:
                st.error("Passwords do not match!")
            else:
                create_user(new_username, new_password, email)
                st.success("Account created! You can now log in.")
                st.session_state.show_signup = False

        if st.button("Back to Login"):
            st.session_state.show_signup = False

    else:
        st.subheader("Login")
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")

        if st.button("Log In"):
            if check_login(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success("Login successful!")
            else:
                st.error("Invalid username or password.")

        if st.button("Create New Account"):
            st.session_state.show_signup = True

# ----------------------
# Quick login for testing
# ----------------------
st.markdown("---")
if st.button("Quick Login as Mitchell"):
    st.session_state.logged_in = True
    st.session_state.username = "mitchell"
    st.success("Logged in as Mitchell (testing account).")
