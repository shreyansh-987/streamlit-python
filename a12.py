
import streamlit as st

st.title("Loan Approval System")

# Initialize session state
if "show_form" not in st.session_state:
    st.session_state.show_form = False

if "show_greeting" not in st.session_state:
    st.session_state.show_greeting = False


# Greeting popup
@st.dialog("Congratulations!")
def greeting():

    st.success(
        f"Hello {st.session_state.name}!"
    )

    st.write("Your details submitted successfully.")

    st.write("Name:", st.session_state.name)
    st.write("Age:", st.session_state.age)
    st.write("Salary:", st.session_state.salary)

    st.title("Your loan is approved!")

    st.balloons()

    if st.button("Close"):
        st.session_state.show_greeting = False
        st.rerun()


# Employee details popup
@st.dialog("Employee Details")
def employee_form():

    name = st.text_input("Enter your name")

    age = st.number_input(
        "Enter your age",
        min_value=18,
        max_value=100
    )

    salary = st.number_input(
        "Enter your salary",
        min_value=0
    )

    if st.button("Submit"):

        if name.strip() == "":
            st.warning("Please enter your name")

        else:
            st.session_state.name = name
            st.session_state.age = age
            st.session_state.salary = salary

            st.session_state.show_form = False
            st.session_state.show_greeting = True

            st.rerun()


# Radio button
x = st.radio(
    "Are you an employee?",
    ("Yes", "No")
)

if x == "Yes":

    st.write("Employee")

    if st.button("Continue"):
        st.session_state.show_form = True

else:

    st.write("Not an employee")

    st.title("Your loan is not approved!!")

    st.session_state.show_form = False
    st.session_state.show_greeting = False


# Display popups separately
if st.session_state.show_form:
    employee_form()

elif st.session_state.show_greeting:
    greeting()
