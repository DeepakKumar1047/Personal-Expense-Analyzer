import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os 
from google import genai


## PAGE CONFIGURATION-----------------

st.set_page_config(page_title="Expense Tracker", page_icon='💰', layout='wide')

#SAMPLE DATA-----------------

sample_data = {
    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10"
    ],
    "Category": [
        "Food", "Travel", "Shopping", "Food", "Travel",
        "Entertainment", "Food", "Shopping", "Travel", "Food"
    ],
    "Amount": [150, 100, 500, 200, 250, 300, 180, 700, 150, 400],
    "Description": [
        "Lunch", "Bus", "Clothes", "Breakfast", "Metro",
        "Movie", "Snacks", "Shoes", "Auto", "Dinner"
    ]
}

df = pd.DataFrame(sample_data)

## SIDEBAR---------------------------

st.sidebar.title("💰Expense analyser💰")
page = st.sidebar.radio("Navigation 🧭", ['__Dashboard__', '__Transactions__', '__Category Analysis__','__AI Expense Assistant__', '__ABOUT PROJECT__', '__Feedback__'])
st.sidebar.divider()

st.sidebar.subheader('Upload your Data')
uploaded_file = st.sidebar.file_uploader("Upload CSV file", type = ['csv'])


if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        required_columns  = ['Date', 'Category', 'Amount', 'Description']


        if not all(col in df.columns for col in required_columns):
            st.error('CSV file must contain Date, Category, Amount and Description columns' )

            st.stop()


    except Exception:
        st.error('Unable to read thisn CSV file.')

        st.stop()

## DATA ClEANIng ==============================
df['Date'] = pd.to_datetime(df['Date'],  errors = 'coerce')
df['Amount'] = pd.to_numeric(df['Amount'], errors= 'coerce')

df = df.dropna(subset=["Date", "Category", "Amount"])

#Basic Calculation==============================

amounts = df["Amount"].to_numpy()

if len(amounts) ==0:
    st.warning('No valid Expense Record found !!')
    st.stop()


total_expense = np.sum(amounts)
average_expense = np.mean(amounts)
minimum_expense = np.min(amounts)
maximum_expense = np.max(amounts)
## Main Dashnboard

col1, col2 = st.columns([1,4])
with col1:
    st.image(os.path.join(os.getcwd(),'imagess','image.png' ), width=150, use_container_width= True)

with col2:
    st.title("Personal Expence Analyser💰")
    st.write('__Track, analyze and understand your spending.💸__')

if page == '__Dashboard__':

    st.subheader('Expense Overview')

    col1, col2, col3, col4 = st.columns(4,border=True)
    col1.metric("Total Expenses", f"₹{total_expense:,.0f}")
    col2.metric("Average Expense", f"₹{average_expense:,.0f}")
    col3.metric("Highest Expense", f"₹{maximum_expense:,.0f}")
    col4.metric("Lowest Expense", f"₹{minimum_expense:,.0f}")

    st.divider()
    ft={
        "family": "serif",
        "color": "blue",
        "weight": "bold",
        "size": 18
    }
    ft2={
            "family": "serif",
            "color": "black",
            "weight": "bold",
            "size": 20
        }

    left, right  = st.columns(2)
    with left:
        st.subheader("Spending by Category")
        category_value = df.groupby('Category')['Amount'].sum()

        fig , ax = plt.subplots()
        ax.bar(category_value.index, category_value.values)
        ax.set_xlabel("Category", fontdict=ft2)
        ax.set_ylabel("Amount", fontdict=ft2)
        ax.set_title("Category-wise Expenses", fontdict=ft)
        plt.xticks(rotation= 30)
        st.pyplot(fig)
        plt.close(fig)

    
    with right:
        st.subheader("Expense Distribution")

        fig, ax = plt.subplots()

        ax.pie(
            category_value.values,
            labels=category_value.index,
            autopct="%1.1f%%"
        )
        

        ax.set_title("Spending Distribution")

        st.pyplot(fig)
        plt.close(fig)

    st.divider()

    st.subheader("Recent Transactions")

    st.dataframe(
        df.sort_values("Date", ascending=False),
        use_container_width=True
    )            



elif page == "__Transactions__":

    st.subheader("All Transactions")

    st.write("Here you can view all your expense records.")

    st.dataframe(
        df.sort_values("Date", ascending=False),
        use_container_width=True
    )

    st.subheader("Expense Summary")

    st.metric("Total Transactions:", len(df), border= True, width=185)
    st.metric("Total Spending: ₹", total_expense, border = True, width=185)

elif page == "__Category Analysis__":

    st.subheader("Category-wise Analysis")

    category_data = df.groupby("Category")["Amount"].sum()

    st.dataframe(category_data)

    fig, ax = plt.subplots()

    ax.barh(category_data.index, category_data.values )

    ax.set_xlabel("Amount (₹)", family= 'serif')
    ax.set_title("Category-wise Spending", family= 'serif')

    st.pyplot(fig)
    plt.close(fig)

    highest_category = category_data.idxmax()

    st.success(
        f"Your highest spending category is {highest_category}🤑."

    )

elif page == "__AI Expense Assistant__":

    st.header("✨ AI Expense Asssistant")

    st.write(
        "Ask Gemini to understand your spending patterns "
        "and get personalized expense insights."
    )

    question = st.text_area(
        "Ask your question",
        placeholder="Example: Predict my expenses for next month."
    )

    consent = st.checkbox(
        "I agree to share my expense data with Google's Gemini API "
        "to generate this response."
    )

    if st.button("✨ Ask Gemini", type="primary"):

        if not question.strip():
            st.warning("Please enter a question.")

        elif not consent:
            st.warning("Please provide consent before sharing your data.")

        else:

            try:
                client = genai.Client(
                    api_key=st.secrets["GEMINI_API_KEY"]
                )

                

                response = client.models.generate_content(
                    model="gemini-helium",
                    contents=question
                )

                st.subheader("🤖 Gemini's Analysis")
                st.write(response.text)

            except Exception as e:
                st.error(f"Something went wrong: {e}")



elif page == "__ABOUT PROJECT__":

    st.title("About Project")

    st.subheader("Project Overview")
    st.write('''Personal Expense Analyzer is a data analysis application built using Python. It helps users understand, track and analyze their daily expenses through interactive visualizations and statistical summaries.

Users can upload their own expense dataset in CSV format and explore their spending patterns through charts, tables and numerical insights.
'''
    )

    st.subheader("Technologies Used 💻")

    st.write("""
    - Python
    - NumPy
    - Pandas
    - Matplotlib
    - Streamlit
    """)

    st.subheader("Key Features")

    st.write("""
    - CSV File Upload
    - Expense Analysis
    - Data Visualization
    - Spending Insights
    """)    

    st.subheader("Project Purpose:")
    st.write("##### This project demonstrates how Python and its data science libraries can be combined to build a simple, interactive and useful data analysis application.")


elif page == "__Feedback__":
    st.header('_FEEDBACK FORM_📃')
    with st.form(key= 'feedback form'):
        name = st.text_input("__Enter your name__", placeholder='your name', required= True)
        gender = st.radio('Gender', ['Male', 'Female', 'Other'])
        age = st.slider('Age', 10, 50, 18)
        st.write(f"Age is {age}")
        Mobile_no = st.number_input("Contact no.", placeholder= "phone no.", required= True)
        About = st.selectbox('About you', ['None','School student', 'College Student','Teacher','Researcher', 'Other'])
        if About == 'Other':
            st.text_area("Please Specify")

        comment = st.text_area('Your feeback:', placeholder= "Write something here...", required=True)  

          

        submitted = st.form_submit_button("Submit")

    if submitted:
        st.balloons()
        st.success("Thank you for your feedback! ❤️")
        st.write("Name:", name)
        st.write("Gender:", gender)
        st.write("Age:", age)
        st.write("Mobile:", Mobile_no)
        st.write("About:", About)
        st.write("Feedback:", comment)









































    































































































































































