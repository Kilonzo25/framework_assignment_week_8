# CORD-19 Research Explorer

A simple Streamlit dashboard to explore COVID-19 research papers using the CORD-19 `metadata.csv`.

## Features

- Interactive year & source filters
- Publications over time
- Top journals bar chart
- Title word cloud
- Source distribution pie chart
- Download filtered data

## Setup

1. Download `metadata.csv` from [Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
2. Create `metadata_sample.csv` (first 10k rows recommended)
3. Install dependencies:

```bash
pip install -r requirements.txt


---

## Run the App

```bash
streamlit run app.py