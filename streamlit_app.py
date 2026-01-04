import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Streamlit Title")
st.header("Streamlit Header")
st.subheader("Streamlit Subheader 1")
st.text("This is a simple text in Streamlit.") 
st.markdown("# Title 1")
st.markdown("## Title 2")
st.markdown("### Title 3")
st.markdown("#### Title 4")
st.markdown("##### Title 5")
st.markdown("###### Title 6")
st.markdown("####### Title 7")

# Input widget example
name = st.text_input("Enter your name:")
if st.button("Greet me"):
    st.write("Hello, ", name)
    st.write("5 + 3 = ", 5 + 3)
    
# DataFrame display example
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)
st.write(df)
st.line_chart(df)

#slidebar

st.sidebar.button("Click Me")
name_txt = st.sidebar.text_input("Enter something in sidebar")
st.sidebar.write("You entered: ", name_txt)
subject = st.sidebar.selectbox("Select Subject", ["Math", "Science", "History"])
st.sidebar.write("You selected: ", subject)
marks = st.sidebar.slider("Select Marks", 0, 100, 1)
st.sidebar.write("Marks: ", marks) 
radio_option = st.sidebar.radio("Choose an option", ["Option 1", "Option 2", "Option 3"])
st.sidebar.write("You chose: ", radio_option)
checkbox = st.sidebar.checkbox("Check me!")
if checkbox:    
    st.sidebar.write("Checkbox is checked!")    
else:
    st.sidebar.write("Checkbox is not checked.")

# CSV file handling
df = pd.read_csv("placement.csv")
st.write(df)
st.dataframe(df)
st.line_chart(df)

# File uploader
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
if uploaded_file is not None:           
    uploaded_df = pd.read_csv(uploaded_file)
    st.write(uploaded_df)
    st.dataframe(uploaded_df)
    st.line_chart(uploaded_df)  
    st.write(df[["ID", "name"]])
    st.write(uploaded_df.describe())    

# Show mean

df = pd.read_csv("students.csv")
st.dataframe(df)
st.write("Mean of marks column: ", df["marks"].mean())
print("Mean of marks column: ", df["marks"].mean())

# image display
from PIL import Image
image = Image.open("ai1.jpg")   

st.image(image, caption="Example Image", use_column_width=True)
st.sidebar.image(image, caption="Sidebar Image", use_column_width=True)
st.write("Image displayed above from example.jpg file.")
st.write("Image displayed in sidebar from example.jpg file.")
st.write("Image displayed above from example.jpg file.")
st.write("Image displayed in sidebar from example.jpg file.")
st.write("Image displayed above from example.jpg file.")

# Combined example with all widgets
st.title("Comprehensive Streamlit App")
st.header("All Widgets Example")
st.subheader("Input Widgets")
age = st.number_input("Enter your age:", min_value=0, max_value=120, value=25)
st.write("Your age is: ", age)      
gender = st.selectbox("Select your gender:", ["Male", "Female", "Other  "])
st.write("Your gender is: ", gender)

hobby = st.multiselect("Select your hobbies:", ["Reading", "Traveling", "Gaming", "Cooking"])
st.write("Your hobbies are: ", hobby)       
radio = st.radio("Choose your favorite color:", ["Red", "Blue", "Green", "Yellow"])
st.write("Your favorite color is: ", radio) 

if gender == "Male":
    st.write(f"Age: {age}, Gender: {gender}, Hobbies: {', '.join(hobby)}, Favorite Color: {radio}")

name1 ="hello"
name2 ="hello2"
name3 ="hello3"

st.write(f"Names are: {name1}, {name2}, {name3}")

# Form example

st.subheader("Form Example")
with st.form(key='my_form'):
    form_name = st.text_input("Enter your name:")
    form_age = st.number_input("Enter your age:", min_value=0, max_value=120, value=25)
    submit_button = st.form_submit_button(label='Submit')   
    if submit_button:
        st.write("Form submitted!")
        st.write("Name: ", form_name)
        st.write("Age: ", form_age) 
        st.write(f"Hello {form_name}, you are {form_age} years old.")

# upload and display image
uploaded_image = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"], accept_multiple_files=True)
for image_file in uploaded_image:
    st.image(image_file, caption="Uploaded Image", use_column_width=True)
    st.write("Image uploaded and displayed above.")


#CHARTS EXAMPLE     
#Line Chart
data = pd.DataFrame({
    'Marks': [1, 2, 3, 4, 5]})
st.line_chart(data)
#bar chart
st.bar_chart(data)
#area chart
st.area_chart(data)
#matplotlib chart
plt.plot(data['Marks'])
st.pyplot(plt)

#Dashboard Example
st.title("Dashboard Example")

st.title("Flipkart KPI Dashboard")

df = pd.read_csv("flipkart_data.csv")

total_orders = df["Orders"].sum()
avg_price = int(df["Price"].mean())
avg_rating = round(df["Rating"].mean(), 2)

st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Orders", total_orders)
col2.metric("Average Price", avg_price)
col3.metric("Average Rating", avg_rating)

#Filter by Category and City

st.title("Filter by Category and City")
category = st.selectbox("Select Category", ["All"] + sorted(df["Category"].unique().tolist()))
city = st.selectbox("Select City", ["All"] + sorted(df["City"].unique().tolist()))

filtered_df = df

if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

if city != "All":
    filtered_df = filtered_df[filtered_df["City"] == city]

st.subheader("Filtered Data")
st.dataframe(filtered_df)


#Simple Chart from Filtered Data

st.title("Simple Chart from Filtered Data")
category = st.selectbox("Category", sorted(df["Category"].unique().tolist()))
filtered_df = df[df["Category"] == category]
st.subheader("Orders by Product")
chart_df = filtered_df.set_index("Product")[["Orders"]]
st.bar_chart(chart_df)