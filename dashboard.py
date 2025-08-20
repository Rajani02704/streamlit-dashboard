import streamlit as st



st.title("Streamlit Dashboard")

menu = st.sidebar.selectbox("Menu", ["Home", "Calculator", "Contact Form",  "To-Do List", "About"])

if menu == "Home":
    st.header("Home")
    st.write("Welcome to the Streamlit dashboard!")


elif menu == "Calculator":
    st.header("Calculator")
    num1 = st.number_input("Enter first number")
    num2 = st.number_input("Enter second number")
    operation = st.selectbox("Choose Operation", ["Add", "Subtract", "Multiply", "Divide"])

    if st.button("Calculate"):
        if operation == "Add":
            result = num1 + num2
        elif operation == "Subtract":
            result = num1 - num2
        elif operation == "Multiply":
            result = num1 * num2
        elif operation == "Divide":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Error: Cannot divide by zero"
        st.success(f"Result: {result}")

elif menu == "Contact Form":
    st.header("Contact Us")
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    msg = st.text_area("Your Message")
    if st.button("Send"):
        if name and email and msg:
            st.success(f"Thanks {name}! Your message was sent.")
        else:
            st.warning("Fill all fields")

elif menu == "To-Do List":
    st.header("Simple To-Do List")

    if "tasks" not in st.session_state:
        st.session_state.tasks = []

    new_task = st.text_input("Add a new task")
    if st.button("Add Task") and new_task:
        st.session_state.tasks.append(new_task)

    for i, task in enumerate(st.session_state.tasks):
        checkbox = st.checkbox(task, key=i)
        if checkbox:
            st.session_state.tasks.pop(i)
            st.experimental_rerun()


elif menu == "About":
    st.header("About")
    st.write("This is a dashboard built using Streamlit.")
