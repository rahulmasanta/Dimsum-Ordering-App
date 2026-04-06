import streamlit as st

st.set_page_config(page_title="Order Feedback 🍜", layout="centered")

st.title("📝 Order Summary & Feedback")

# Check if cart exists
if "cart" not in st.session_state or len(st.session_state.cart) == 0:
    st.warning("⚠️ No items in cart!")
    st.stop()

# Show ordered items
st.subheader("🛒 Your Ordered Items")

total = 0
for item, price in st.session_state.cart:
    st.write(f"{item} - ₹{price}")
    total += price

st.write(f"### 💰 Total Bill: ₹{total}")

st.subheader("💳 Payment Section")

name = st.text_input("Enter your name")
st.text_input("Enter your Contact no")
st.text_input("Enter your Email Id")
st.text_area("Enter your full address")
payment_method = st.selectbox("Select Payment Method", ["UPI", "Card", "Cash on Delivery"])

if st.button("Place Order"):
    st.session_state["cart"] = []
    st.switch_page("pages/review.py")
    
