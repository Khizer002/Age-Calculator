import streamlit as st
from datetime import date
from dateutil.relativedelta import relativedelta

st.title("Age Calculator")
dob=st.date_input(
    "Enter Your DOB",
    min_value=date(1900,1,1),
    max_value=date.today(),
    value=date(2000,1,1)
)
if st.button("Calculate Age"):
    today=date.today()
    age=relativedelta(today,dob)

    st.success(f"You are {age.years} years, {age.months} months and {age.days} days old")
    st.balloons()