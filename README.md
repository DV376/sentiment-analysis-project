# sentiment-analysis-project
# Social Media Sentiment Analyzer

Analyzing 14,640 real airline tweets using NLP and Python.

## Tech Stack
Python, Pandas, NLTK, TextBlob, Matplotlib, WordCloud, Streamlit

## Features
- Text cleaning (stopwords, URLs, punctuation removal)
- Sentiment classification (positive/negative/neutral)
- 42% accuracy using TextBlob rule-based NLP
- Per-airline sentiment breakdown
- Live sentiment predictor dashboard

## Key Finding
US Airways has the highest negative sentiment (77.7%)
Virgin America has the best positive sentiment (30.2%)

## Why 42% accuracy?
TextBlob scores words individually without understanding context,
so it cannot detect sarcasm or airline-specific language.
