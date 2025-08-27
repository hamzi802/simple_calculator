import streamlit as st

def main():
    st.set_page_config(page_title="Simple Calculator", layout="centered")
    st.title("🧮 Simple Calculator")

    # Input numbers
    num1 = st.number_input("Enter first number", value=0.0,format="%.2f")
    num2 = st.number_input("Enter second number", value=0.0,format="%.2f")

    # Operation selection
    operation = st.selectbox("Choose operation", ["Add", "Subtract", "Multiply", "Divide"])

    if st.button("Calculate"):
        if operation == "Add":
            result = num1 + num2
        elif operation == "Subtract":
            result = num1 - num2
        elif operation == "Multiply":
            result = num1 * num2
        elif operation == "Divide":
            if num2 == 0:
                st.error("❌ Cannot divide by zero")
                return
            result = num1 / num2
        else:
            st.error("Unknown operation")
            return

        st.success(f"✅ Result: {result}")

if __name__ == "__main__":
    main()
