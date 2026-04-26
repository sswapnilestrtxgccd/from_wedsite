import streamlit as st

name =st.text_input("Enter your name")
age =st.text_input("Enter your age")
adress =st.text_area("Enter your address")
classdata = st.selectbox("enter your class",
                         (1,2,3,4,5,6,7,8,9,10))

button =st.button("done")
if button:
           st.markdown(f"""
            name: {name}
            age: {age}
            classdata: {classdata}
            )""")