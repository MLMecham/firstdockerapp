import streamlit as st
import time

def gen(words):
    for word in words.split():
        yield word + " "
        time.sleep(0.1)

# Page title
st.title("Pokémon Battle Arena")

with st.echo():
    st.write_stream(gen('This will be streamed'))

button = st.button('log in')
if button:
    st.write("You are now logged in!")
else:
    st.write("Please click the button to log in.")

# Draw a square (using Markdown for simplicity)
st.markdown(
    """
    <div style="
        width:200px;
        height:200px;
        background-color:lightblue;
        margin:auto;
        display:flex;
        align-items:center;
        justify-content:center;
        border: 2px solid black;
        border-radius: 8px;">
        <p style="text-align:center;">Arena</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.balloons()
