import streamlit as st

st.set_page_config(
    page_title="Healthybites",
    page_icon="🍱",
    layout="wide"
)

st.title("🍱 Welcome to Healthybites")

st.subheader("Healthy Food, Homemade Taste!")

st.write(
    "Your Online Food Delivery Portal"
)

st.header("Our Food Categories")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🏠 Homemade Food")
    st.write("Fresh homemade meals")

with col2:
    st.subheader("🥗 Diet Food")
    st.write("Healthy balanced meals")

with col3:
    st.subheader("💪 Fitness Food")
    st.write("Nutritious fitness meals")

st.success("Welcome to Healthybites!")
