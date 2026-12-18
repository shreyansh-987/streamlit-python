import streamlit as st
st.title("simple calculator")

number1 = st.number_input("enter your first number")
number2 = st.number_input("enter your second number")

operation =st.selectbox("choose operation",["add","sub","mul","div"])
if st.button("calculate"):
    if operation == "add":
      result = number1+number2
      st.success(result)
    elif operation == "sub":
        result = number1-number2
        st.success(result)
    elif operation == "mul":
        st.success(number1*number2)
        result = number1*number2
    elif operation == "div":
        result = number1/number2
        st.success(result)


