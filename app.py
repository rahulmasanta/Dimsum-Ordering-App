import streamlit as st

# Page config
st.set_page_config(page_title="Dimsum Ordering App 🍜", layout="centered")

# Initialize session state for cart FIRST
if "cart" not in st.session_state:
    st.session_state.cart = []

# Title
st.title("🍜 Dimsum Menu & Ordering ")

# Food Display
col1, col2, col3, col4, col5 = st.columns(5)

col1.write("Steamed Dumplings")
col1.image("artifacts/images/Steamed Dumplings.jpg")
col1.write("**₹120**")

col2.write("Fried Wontons")
col2.image("artifacts/images/Fried Wontons.jpg")
col2.write("**₹100**")

col3.write("Bao Buns")
col3.image("artifacts/images/Bao Buns.jpg")
col3.write("**₹150**")

col4.write("Spring Rolls")
col4.image("artifacts/images/Spring Rolls.jpg")
col4.write("**₹90**")

col5.write("Siu Mai")
col5.image("artifacts/images/Siu Mai.jpg")
col5.write("**₹130**")

# Menu data
menu = {
    "🥟 Steamed Dumplings": 120,
    "🍤 Fried Wontons": 100,
    "🥯 Bao Buns": 150,
    "🍜 Spring Rolls": 90,
    "🥢 Siu Mai": 130
}

# Display menu
st.header("📋 Menu")

for item, price in menu.items():
    col1, col2 = st.columns([3, 1])

    with col1:
        st.write(f"{item} - ₹{price}")

    with col2:
        if st.button("Add", key=item):
            st.session_state.cart.append((item, price))
            st.success(f"{item} added!")

# Show Cart
st.subheader("🛒 Your Cart")

if st.session_state.cart:
    total = 0
    for item, price in st.session_state.cart:
        st.write(f"{item} - ₹{price}")
        total += price

    st.write(f"### Total: ₹{total}")
else:
    st.write("Cart is empty")

# Submit button (navigate ONLY here)
if st.button("Proceed to Order"):
    st.switch_page("pages/payment.py")