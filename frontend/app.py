import streamlit as st

# Page title
st.title("Pokémon Battle Arena")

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
