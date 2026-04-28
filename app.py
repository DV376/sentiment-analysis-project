import streamlit as st
import pandas as pd
from textblob import TextBlob
import plotly.express as px
import os

st.set_page_config(page_title="Sentiment Analyzer", layout="wide")
st.title("Social Media Sentiment Analyzer")
st.markdown("Analyzing real airline tweets using NLP")

# --- Live Predictor ---
st.subheader("Try it yourself")
user_input = st.text_area("Enter any tweet or comment:", height=100)

if st.button("Analyze"):
    if user_input.strip():
        polarity = TextBlob(user_input).sentiment.polarity
        if polarity > 0.1:
            st.success(f"Positive — polarity score: {polarity:.2f}")
        elif polarity < -0.1:
            st.error(f"Negative — polarity score: {polarity:.2f}")
        else:
            st.info(f"Neutral — polarity score: {polarity:.2f}")

st.divider()

# --- Dataset Analytics ---
st.subheader("Dataset Insights")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, 'data', 'Tweets.csv'))
df = df[['text', 'airline_sentiment', 'airline']]
df.columns = ['text', 'label', 'airline']
df = df.dropna()

# Metrics row
col1, col2, col3 = st.columns(3)
counts = df['label'].value_counts()
col1.metric("Negative Tweets", counts.get('negative', 0))
col2.metric("Neutral Tweets", counts.get('neutral', 0))
col3.metric("Positive Tweets", counts.get('positive', 0))

st.divider()

# Pie chart
fig1 = px.pie(
    values=counts.values,
    names=counts.index,
    title="Overall Sentiment Distribution",
    color_discrete_map={
        'negative':'#e74c3c',
        'neutral':'#95a5a6',
        'positive':'#2ecc71'
    }
)
st.plotly_chart(fig1)

# Per airline bar chart
st.subheader("Sentiment by Airline")
airline_sentiment = df.groupby(['airline', 'label']).size().unstack(fill_value=0)
airline_pct = airline_sentiment.div(airline_sentiment.sum(axis=1), axis=0) * 100
fig2 = px.bar(
    airline_pct,
    barmode='group',
    title='Sentiment % by Airline',
    color_discrete_map={
        'negative':'#e74c3c',
        'neutral':'#95a5a6',
        'positive':'#2ecc71'
    }
)
st.plotly_chart(fig2)