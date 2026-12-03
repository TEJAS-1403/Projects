import streamlit as st
import pandas as pd

st.title("hello, Streamlit !")
st.write(":streamlit: This is your first Streamlit app")
st.text("lets get started!")

#conditional logic
name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.success(f"Hello, {name}! Welcome to Streamlit.")


# file uploading
st.text("Upload a CSV file:")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df)


st.header("This is a header")
st.success("This is a success message")
st.markdown("This is a markdown text. You can use **Markdown** syntax here. **Bold**, *italic*, and [links](https://streamlit.io) are supported.")
st.code("for i in range(5):\n    print(i)", language="python")

st.text_input("Enter your favorite programming language:")
st.text_area("Enter your feedback:")
st.number_input("Enter a number:", min_value=0, max_value=100)
st.slider("Select a value:", 0,100)
st.selectbox("Choose an option:", ["Python", "JavaScript", "Java", "C++"])
st.multiselect("Select topics:", ["encapsulation", "Inheritance", "Polymorphism", "Abstraction"])
st.radio("Pick one: ",["option A","Option B"])
st.checkbox("Agree to terms and conditions")

option = st.radio("Choose view", ["Show Chart", "Show Table"])
if option == "Show Chart":
    st.write("This is the chart view.")
else:
    st.write("This is the table view.")


with st.form("login form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")
    if submitted:

        st.write(f"Welcome, {username}!")