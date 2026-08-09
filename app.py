import streamlit as st
from datetime import date

from predict import predict_audience, theater_info


# Page configuration

st.set_page_config(
    page_title="Cinema Audience Forecasting",
    page_icon="🎬",
    layout="centered"
)


# Title

st.title("Cinema Audience Forecasting")

st.write(
    "Predict the expected cinema audience for a selected "
    "theater and show date."
)


# Theater selection

theater_ids = sorted(
    theater_info["book_theater_id"]
    .dropna()
    .astype(str)
    .unique()
)

theater_id = st.selectbox(
    "Select Theater",
    theater_ids
)


# Date selection

show_date = st.date_input(
    "Select Show Date",
    value=date.today()
)


# Prediction

if st.button("Predict Audience"):

    try:

        prediction = predict_audience(
            theater_id,
            show_date
        )

        st.success(
            f"Predicted audience: {prediction} people"
        )

    except Exception as e:

        st.error(
            f"Prediction failed: {e}"
        )