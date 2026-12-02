import streamlit as st

st.set_page_config(
    page_title="Healthybites",
    page_icon="🍱",
    layout="wide"
)

st.title("🍱 Healthybites")
st.subheader("Healthy Food, Homemade Taste!")

st.sidebar.title("Food Menu")

category = st.sidebar.selectbox(
    "Select Category",
    ["Home", "Homemade Food", "Diet Food", "Fitness Food"]
)

if category == "Home":
    st.header("Welcome to Healthybites ❤️")
    st.write("Fresh, Healthy and Homemade Food.")

elif category == "Homemade Food":
    st.header("🏠 Homemade Food")

    st.write("🍛 Chapati Bhaji - ₹60")
    st.write("🍚 Dal Rice - ₹70")
    st.write("🍱 Homemade Thali - ₹100")
    st.write("🥘 Puran Poli - ₹80")

elif category == "Diet Food":
    st.header("🥗 Diet Food")

    st.write("🥗 Fruit Salad - ₹80")
    st.write("🥒 Vegetable Salad - ₹70")
    st.write("🥣 Healthy Breakfast - ₹90")

elif category == "Fitness Food":
    st.header("💪 Fitness Food")

    st.write("🌱 Sprouts Salad - ₹60")
    st.write("🥗 Protein Rich Meal - ₹120")
    st.write("🍱 Healthy Meal Combo - ₹150")

st.sidebar.markdown("---")
st.sidebar.write("Healthybites © 2026")
