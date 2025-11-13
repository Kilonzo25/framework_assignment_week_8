# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

# Page config
st.set_page_config(page_title="CORD-19 Explorer", layout="wide")
st.title(" CORD-19 Research Papers Explorer")
st.markdown("Interactive analysis of COVID-19 research metadata from 2019–2022")

# --- Load Data ---
@st.cache_data
def load_data():
    # Use sample for demo; replace with full path if needed
    file_path = "metadata_sample.csv"
    if not os.path.exists(file_path):
        st.error("metadata_sample.csv not found. Please add it to the folder.")
        st.stop()
    
    # Load only needed columns to save memory
    df = pd.read_csv(
        file_path,
        usecols=['cord_uid', 'title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x'],
        parse_dates=['publish_time'],
        low_memory=False
    )
    return df

df = load_data()

# --- Data Cleaning ---
@st.cache_data
def clean_data(df):
    df = df.copy()
    
    # Drop rows without title
    df = df.dropna(subset=['title'])
    
    # Extract year
    df['year'] = df['publish_time'].dt.year
    
    # Filter reasonable years (2019–2022)
    df = df[df['year'].between(2019, 2022)]
    
    # Abstract word count
    df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(str(x).split()))
    
    # Title word count
    df['title_word_count'] = df['title'].apply(lambda x: len(str(x).split()))
    
    return df

df_clean = clean_data(df)

# --- Sidebar Filters ---
st.sidebar.header("Filters")
year_range = st.sidebar.slider(
    "Select Publication Year",
    min_value=2019,
    max_value=2022,
    value=(2020, 2021)
)

source_filter = st.sidebar.multiselect(
    "Select Source",
    options=sorted(df_clean['source_x'].dropna().unique()),
    default=['PMC', 'MedRxiv']
)

# Apply filters
mask = (
    df_clean['year'].between(year_range[0], year_range[1]) &
    df_clean['source_x'].isin(source_filter)
)
df_filtered = df_clean[mask]

st.sidebar.write(f"Showing {len(df_filtered):,} papers")

# --- Main Dashboard ---
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Papers (Filtered)", len(df_filtered))
    st.metric("Avg. Abstract Words", int(df_filtered['abstract_word_count'].mean()))

with col2:
    st.metric("Journals", df_filtered['journal'].nunique())
    st.metric("Avg. Title Words", int(df_filtered['title_word_count'].mean()))

# --- Visualization 1: Publications Over Time ---
st.subheader("📈 Publications by Year")
year_counts = df_filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color='skyblue', edgecolor='navy')
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
ax.set_title("COVID-19 Papers by Publication Year")
st.pyplot(fig)

# --- Visualization 2: Top Journals ---
st.subheader("📰 Top 10 Journals")
top_journals = df_filtered['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis", ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_title("Top 10 Journals Publishing COVID-19 Research")
st.pyplot(fig)

# --- Visualization 3: Word Cloud of Titles ---
st.subheader("☁️ Word Cloud of Paper Titles")
title_text = " ".join(df_filtered['title'].dropna().astype(str))
if title_text.strip():
    wordcloud = WordCloud(width=800, height=400, background_color='white', max_words=100).generate(title_text)
    fig, ax = plt.subplots()
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis("off")
    st	plt.pyplot(fig)
else:
    st.write("No titles available for word cloud.")

# --- Visualization 4: Papers by Source ---
st.subheader("📊 Papers by Source")
source_counts = df_filtered['source_x'].value_counts()
fig, ax = plt.subplots()
ax.pie(source_counts.values, labels=source_counts.index, autopct='%1.1f%%', startangle=90)
ax.set_title("Distribution of Papers by Source")
st.pyplot(fig)

# --- Data Table ---
st.subheader("📄 Sample of Data")
st.dataframe(df_filtered[['title', 'journal', 'year', 'source_x']].head(100), use_container_width=True)

# --- Download Option ---
csv = df_filtered.to_csv(index=False).encode()
st.download_button("Download Filtered Data", csv, "cord19_filtered.csv", "text/csv")