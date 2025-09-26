# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned data
@st.cache_data
def load_data():
    return pd.read_csv('metadata_clean.csv')

df = load_data()

# App title and description
st.title("CORD-19 Data Explorer")
st.write("Explore patterns in COVID-19 research papers from the CORD-19 dataset")

# Display basic statistics
st.header("Dataset Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Papers", len(df))
col2.metric("Years Covered", f"{int(df['year'].min())} - {int(df['year'].max())}")
col3.metric("Unique Journals", df['journal'].nunique())

# Year filter
st.header("Filter by Year")
year_range = st.slider("Select year range", 
                      int(df['year'].min()), 
                      int(df['year'].max()), 
                      (2020, 2021))

# Filter data
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Publications over time
st.subheader(f"Publications: {year_range[0]} - {year_range[1]}")
year_counts = filtered_df['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Source distribution
st.subheader("Source Distribution")
source_counts = filtered_df['source_x'].value_counts()
st.bar_chart(source_counts)

# Sample data table
st.subheader("Sample Data")
st.dataframe(filtered_df[['title', 'journal', 'year']].head(10))