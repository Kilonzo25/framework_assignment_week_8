# CORD-19 Data Analysis Report

## Key Findings

1. **Publication Surge in 2020**: Over 60% of papers were published in 2020, showing rapid research response.
2. **Top Journals**: *PLoS One*, *medRxiv*, and *BMJ* dominate preprints and publications.
3. **Source Distribution**: ~40% from PMC, 30% medRxiv — preprints played a huge role.
4. **Common Title Words**: "COVID-19", "SARS-CoV-2", "pandemic", "clinical", "patients".

## Challenges Faced

- Large file size → used sampling and column selection.
- Missing abstracts → filled with empty strings for word count.
- Date parsing issues → used `parse_dates` and filtered invalid years.

## What I Learned

- Efficient pandas memory usage (`usecols`, `low_memory=False`)
- Streamlit caching with `@st.cache_data`
- Interactive filtering improves user experience
- Word clouds are fun but need clean text

## Future Improvements

- Add search bar for titles/authors
- Topic modeling with abstracts
- Compare preprints vs. peer-reviewed