import streamlit as st
import pandas as pd
import numpy as np
st.title("Hello everyone this is our first Application!!!")

st.write("Below is our data of Employees")

data1=pd.DataFrame({
    "Emp_ID":[101,102,103,104],
    "Emp_Name":["Sachin","Rahul","Virat","Yash"]
})

st.write(data1)

data2=pd.DataFrame(np.random.randn(25,3),columns=["A","B","C"])
st.line_chart(data2)
st.bar_chart(data2)

