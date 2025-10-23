import streamlit as st

if st.session_state.get("logged_in"):
    st.write(f"Hello, {st.session_state.username}!")

st.title("This is the front page")


st.write('returning users login')
st.write('new users create account')