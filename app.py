import streamlit as st
import numpy as np
import pandas as pd
from datetime import datetime, time
import matplotlib.pyplot as plt

#st.title("Welcome to My Streamlit App")
#st.write("Hello!")
#st.button("Click Me")

st.set_page_config(page_title="My Streamlit Demo", layout="wide")
st.title("My Streamlit Demo Application")
data=pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [24, 30, 22, 35],
    "Department": ["HR", "Engineering", "Marketing", "Finance"]
})
mortality=pd.read_csv("MortalityDataset.csv")
st.subheader("Sample dataset")
#st.dataframe(mortality)

#create a page with :
#1.Import datset and display as your table
#2. Create a filter with selection buttons

left, right = st.columns(2)
if left.button("Alive", icon="😃", width="stretch"):
    filtered_data=mortality[mortality['MORT']=='alive']
    left.dataframe(filtered_data)
if right.button("Dead", icon="😢", width="stretch"):
    filtered_data=mortality[mortality['MORT']=='dead']
    right.dataframe(filtered_data)  

unique_values=mortality['BLOOD'].unique().tolist()
options=st.multiselect("Select Blood Type", unique_values #, default=["o"]
)
#st.write("You selected:", options)

st.dataframe(mortality[mortality['BLOOD'].isin(options)])


#calculator
st.subheader("Sample Calculator")
num1 = st.select_slider("Select first number", options=[1,2,3,4,5,6,7,8,9])
num2 = st.select_slider("Select second number", options=[1,2,3,4,5,6,7,8,9])

st.write("You selected:", num1, "and", num2)
st.write("Sum:", num1 + num2)
st.write("Difference:", num1 - num2)    
st.write("Product:", num1 * num2)
st.write("Quotient:", num1 / num2 if num2 != 0 else "Undefined (division by zero)")

st.title("Streamlit Elements and widgets demonstration")
st.header("An overview of streamlit Features")
st.subheader("Streamlit is an amazing tool for interactive web application !")
#Text
st.text("This is simple text output using the text element.")
st.write("You can also use write to render markdown, Dataframe, or other objects.")
#Markdown
st.markdown("### Markdown Support")
st.markdown("Streamlit Supports **Markdown** including _italic_, **bold**, and `code` formatting.")
#Code
st.code("st.title('Streamlit App')", language='python')

#Metrics
st.markdown("### Metrics Widgets")
st.metric(label="Revenue", value="$120,000", delta="$5000", delta_color="normal")
st.metric(label="User Growth", value="$2,500", delta="-200", delta_color="normal")
################################################################
st.subheader("Selection Widgets")

agree=st.checkbox("I agree to the terms and conditions")
feedback=st.feedback("thumbs")

tags=st.pills("Select your favorite programming languages", ["Python", "JavaScript", "C++", "Java", "Go"])
status=st.segmented_control("Select your status", options=["Active", "Inactive", "Pending"])
enabled=st.toggle("Enable notifications")
choice_select=st.selectbox("Select your country", options=["USA", "Canada", "UK", "Australia"])
################################################################
st.subheader("Slider & Inputs")

number=st.slider("pick a number", 0, 100)
size=st.select_slider("Pick a size",["S", "M", "L", "XL"])
name= st.text_input("Enter your name")
num_input=st.number_input("Pick a number",0, 10)
text_area=st.text_area("Text to translate")
st.subheader("Date & Time Input")
birthday=st.date_input("Your birthday")
meeting_time=st.time_input("Meeting time", time(9,0))
###############################################################
st.subheader("File & Media Inputs")
uploaded_file=st.file_uploader("Upload a file")
if uploaded_file:
    df_uploaded=pd.read_csv(uploaded_file)
    st.dataframe(df_uploaded)

audio=st.audio_input("Record your voice")

Photo=st.camera_input("Take a picture")

color=st.color_picker("Pick a color")

st.subheader("User input summary")
################################################################
st.write({
    "Agree to terms": agree,
    "Feedback": feedback,
    "Selected Tags": tags,
    "Status": status,
    "Notifications Enabled": enabled,
    "Country": choice_select,
    "Number": number,
    "Size": size,
    "Name": name,
    "Number Input": num_input,
    "Text Area": text_area,
    "Birthday": birthday,
    "Meeting Time": meeting_time,
})
################################################################
st.set_page_config(page_title="Data Display & Visualization", layout="wide")

st.title("Data Display & Visualization in Streamlit")

data= pd.DataFrame({
    "Month":["Jan","Feb","Mar","Apr","May","Jun"],
    "Sales":[1500,1800,1700,2000,2200,2100],
    "Profit":[200,250,230,300,350,320]
})
st.subheader("Data display")
st.write(data)
st.write("Dataframe using st.dataframe()")
st.dataframe(data)
st.write("Static table using st.table()")
st.table(data)
################################################################
st.subheader("Built in streamlit charts")

st.line_chart(data.set_index("Month")[["Sales"]])
st.bar_chart(data.set_index("Month")[["Profit"]])
st.area_chart(data.set_index("Month")[["Sales","Profit"]])
################################################################
st.subheader("Matplotlib Visualization")

fig, ax = plt.subplots()
ax.plot(data["Month"], data["Sales"], marker='o', label="Sales")
ax.plot(data["Month"], data["Profit"], marker='s', label="Profit")
ax.set_xlabel("Month")
ax.set_ylabel("Amount")
ax.set_title("Sales and Profit Over Months")
ax.legend()
st.pyplot(fig)
################################################################

st.header("Forms & Input Handling")

with st.form("student_form"):
    name=st.text_input("Enter your name")
    marks=st.number_input("Enter your marks",0,100)
    submit=st.form_submit_button("Submit")

if submit:
    st.success(f"Form submitted! Name: {name}, Marks: {marks}")

