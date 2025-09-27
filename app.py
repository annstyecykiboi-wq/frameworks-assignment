import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image

# Load data
df = pd.read_csv('metadata.csv')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# App title and description
st.title("CORD-19 Data Explorer")
st.write("Explore trends in COVID-19 research papers from the CORD-19 dataset.")

# Interactive widgets
st.sidebar.header("Filter Options")
year_range = st.sidebar.slider("Select Year Range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
journal_options = ['All'] + list(df['journal'].dropna().unique())
selected_journal = st.sidebar.selectbox("Select Journal", journal_options)

# Filter data
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
if selected_journal != 'All':
    filtered_df = filtered_df[filtered_df['journal'] == selected_journal]

# Display data sample
st.subheader("Sample Data")
st.dataframe(filtered_df[['cord_uid', 'title', 'journal', 'publish_time']].head())

# Display visualizations
st.subheader("Visualizations")

# Publications by year
st.image('publications_by_year.png', caption='Publications by Year')

# Top journals
st.image('top_journals.png', caption='Top 5 Journals')

# Word cloud
st.image('title_wordcloud.png', caption='Word Cloud of Titles')

# Source distribution
st.image('source_distribution.png', caption='Papers by Source')

# Display basic stats
st.subheader("Basic Statistics")
st.write(f"Total papers in filtered dataset: {len(filtered_df)}")
st.write(f"Unique journals: {filtered_df['journal'].nunique()}")