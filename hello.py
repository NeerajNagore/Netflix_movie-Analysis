import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px  # For interactive plots

# Set page config
st.set_page_config(
    page_title="My Visualization Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "Data Overview", "Visualizations", "Tasks"]
)

# Load data (replace with your data)
@st.cache_data
def load_data():
    return pd.read_csv("assets/data.csv")

df = load_data()

# Home Page
if page == "Home":
    st.title("Welcome to My Visualization Project!")
    st.write("""
    This app showcases all my visualizations and tasks.
    Use the sidebar to navigate.
    """)

# Data Overview Page
elif page == "Data Overview":
    st.title("Data Overview")
    st.dataframe(df.head())
    st.write("Summary Statistics:")
    st.write(df.describe())

# Visualizations Page
elif page == "Visualizations":
    st.title("Visualizations")
    
    # Example 1: Matplotlib Plot
    st.subheader("Matplotlib Example")
    fig, ax = plt.subplots()
    sns.histplot(df['column_1'], kde=True, ax=ax)
    st.pyplot(fig)
    
    # Example 2: Plotly Interactive Plot
    st.subheader("Interactive Plotly Plot")
    fig = px.scatter(df, x='column_1', y='column_2', color='column_3')
    st.plotly_chart(fig, use_container_width=True)

# Tasks Page
elif page == "Tasks":
    st.title("Tasks")
    st.write("Here are the tasks completed:")
    task = st.selectbox("Select a task", ["Task 1", "Task 2"])
    if task == "Task 1":
        st.write("Details for Task 1...")
    else:
        st.write("Details for Task 2...")