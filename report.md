# CORD-19 Data Analysis Report

## Overview
This project analyzes the CORD-19 metadata.csv dataset to explore trends in COVID-19 research papers. Key tasks include data cleaning, basic analysis, visualization, and building a Streamlit app.

## Findings
- **Publication Trends**: Most papers were published in 2020-2021, reflecting the peak of COVID-19 research.
- **Top Journals**: Journals like "PLoS One" and "BMJ" were frequent publishers.
- **Title Words**: Common words include "COVID-19", "SARS-CoV-2", and "pandemic".
- **Sources**: PubMed and Elsevier were major sources of papers.

## Visualizations
- Bar chart of publications by year shows a spike in 2020.
- Top journals bar chart highlights key publishers.
- Word cloud emphasizes COVID-related terms.
- Source distribution shows dominance of specific repositories.

## Challenges
- Handling missing data in `abstract` and `journal` required careful decisions.
- Large dataset size slowed processing; used a subset for testing.
- Streamlit app required pre-generating plots due to rendering issues.

## Learning
- Gained proficiency in pandas for data cleaning and analysis.
- Learned to create interactive apps with Streamlit.
- Improved visualization skills using matplotlib and wordcloud.