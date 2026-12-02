import streamlit as st

st.set_page_config(
    page_title="Healthybites",
    page_icon="🍱"
)

st.title("🍱 Healthybites")
st.subheader("Healthy Food, Homemade Taste!")

if "cart" not in st.session_state:
    st.session_state.cart = []

food_items = {
    "Homemade Food": {
        "Chapati Bhaji": 60,
        "Dal Rice": 70,
        "Homemade Thali": 100
    },
    "Diet Food": {
        "Fruit Salad": 80,
        "Vegetable Salad": 70,
        "Healthy Breakfast": 90
    },
    "Fitness Food": {
        "Sprouts Salad": 60,
        "Protein Rich Meal": 120,
        "Healthy Meal Combo": 150
    }
}

menu = st.sidebar.selectbox(
    "Select Menu",
    ["Home", "Homemade Food", "Diet Food",
     "Fitness Food", "My Cart"]
)

if menu == "Home":
    st.header("Welcome to Healthybites ❤️")
    st.write("Healthy Food, Homemade Taste!")

elif menu in food_items:

    st.header(menu)

    for food, price in food_items[menu].items():

        st.subheader(food)
        st.write(f"Price: ₹{price}")

        quantity = st.number_input(
            f"Quantity - {food}",
            min_value=1,
            max_value=10,
            key=food
        )

        if st.button("Add to Cart", key="add_" + food):
            st.session_state.cart.append({
                "name": food,
                "price": price,
                "quantity": quantity
            })

            st.success("Added to Cart!")

elif menu == "My Cart":

    st.header("🛒 My Cart")

    total = 0

    for item in
    st.session_state.cart:

        amount = item["price"] * item["quantity"]
        total += amount

        st.write(
            f'{item["name"]} × {item["quantity"]} = ₹{amount}'
        )

    st.subheader(f"Total Bill: ₹{total}")

    if st.button("Place Order"):

        if st.session_state.cart:
            st.success("Your Order Placed Successfully! 🎉")
            st.session_state.cart = []
        else:
            st.warning("Your Cart is Empty!")
