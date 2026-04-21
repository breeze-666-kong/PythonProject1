import streamlit as st
st.title("DeepSeek")
st.header("DeepSeek")
st.subheader("DeepSeek")
st.write("DeepSeek")
student_data = {
    "姓名": ["王林", "李慕婉", "贝罗", "莫厉海", "石萧"],
    "学号": ["20260001", "20260002", "20260003", "20260004", "20260005"],
    "语文": [98, 90, 59, 29, 80],
    "数学": [88, 78, 65, 70, 39],
    "英语": [99, 89, 87, 59, 62],
    "总分": [285, 257, 211, 158, 181]
}
st.table(student_data)
gender= st.radio(" 性别",["男","女"])
st.write(gender)
a= st.text_input("姓名")
st.write(a)
a= st.text_input("姓名",type="password")
st.write(a)