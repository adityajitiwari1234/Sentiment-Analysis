import streamlit as st  

import pandas as pd

from sentiment_analyzer import analyzer_sentiment

st.title("Customer Reviews Sentiment Analysis")

option = st.sidebar.selectbox( "Choose option",
    ["Single Review Analysis","Upload CSV Reviews"]
   
)

if option == "Single Review Analysis":

    review = st.text_area("Enter Customer Review")

    if st.button("Analyze Sentiments"):

        result = analyzer_sentiment(review)

        st.subheader("Sentiment Result")

        if result == "Positive":
            st.success("Positive Review")

        elif result == "Negative":
            st.error("Negative Review ")

        else:
            st.warning ("Neutral Review")

if option == "Upload CSV Reviews":

    file = st.file_uploader("Upload CSV file")

    if file:
        
        df = pd.read_csv(file)

        sentiments = []
        print(df.columns)

        for review in df["Review"]:
            sentiment = analyzer_sentiment(review)
            sentiments.append(sentiment)

        df["Sentiment"] = sentiments

        st.write(df)

        st.bar_chart(df["Sentiment"].value_counts())