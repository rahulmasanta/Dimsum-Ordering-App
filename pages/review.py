import streamlit as st

st.success("✅ Thank you for your Order!")
# Feedback form
st.subheader("💬 Give Your Feedback")

name = st.text_input("Your Name")
import streamlit as st

stars = st.radio(
    "Rate:",
    [1, 2, 3, 4, 5],
    format_func=lambda x: "⭐" * x,
    horizontal=True
)

st.write("Selected:", stars)
feedback = st.text_area("Write your feedback")

if st.button("Submit Feedback"):
    st.success("✅ Thank you for your feedback!")
    st.switch_page("app.py")
  