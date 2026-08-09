import streamlit as st
import pandas as pd
from datetime import date

from predict import predict_audience, theater_info


# Page configuration

st.set_page_config(
    page_title="Cinema Audience Forecasting",
    page_icon="🎬",
    layout="centered",
)


# Custom styling

st.markdown(
    """
    <style>

    /* Import fonts */
    @import url('https://fonts.googleapis.com/css2?family=Raleway:wght@600;700;800&family=Roboto:wght@400;500;700&display=swap');


    /* Main application */
    .stApp {
        background-color: rgba(255, 210, 218, 0.2);
    }


    /* Everything except the main heading */
    html,
    body,
    [class*="st-"] {
        font-family: 'Roboto', sans-serif;
    }


    /* Main heading */
    h1 {
        font-family: 'Raleway', sans-serif !important;
        font-weight: 700 ;
        text-align: center;
        color: #000000;
    }


    /* Regular text */
    p,
    label,
    .stMarkdown {
        font-family: 'Roboto', sans-serif;
        text-align: center;
    }

    /* Input boxes 
    div[data-baseweb="select"] > div {
        color: #000000;
        border: 1px solid #d9d9d9;
        border-radius: 8px;
    }*/


    /* Button */
    div.stButton {
        display: flex;
        justify-content: center;
        align-items: center;
    }


    div.stButton > button {
        background-color: #FFC8D2;
        border: none;
        color: #363636;
        border-radius: 8px;
        font-family: 'Roboto', sans-serif;
        font-weight: 700;
        padding: 0.6rem 2rem;
        transition: opacity 0.2s ease;
    }


    /* Button hover */
    div.stButton > button:hover {
        background-color: #FFC8D2;
        opacity: 0.85;
    }


    /* Success message */
    div[data-testid="stAlert"] {
        text-align: center;
        font-family: 'Roboto', sans-serif;
    }


    </style>
    """,
    unsafe_allow_html=True,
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


def format_theater(theater_id):

    theater = theater_info[
        theater_info["book_theater_id"] == theater_id
    ].iloc[0]

    location = theater["location_name"]

    if pd.isna(location):
        location = "Location unavailable"

    theater_type = theater["theater_type"]

    average_audience = theater["theater_mean_visits"]

    if pd.isna(average_audience):
        average_text = "Avg. unavailable"
    else:
        average_text = (
            f"Avg. {round(average_audience)} people"
        )

    return (
        f"{location} · "
        f"{theater_type} · "
        f"{average_text}"
    )


theater_id = st.selectbox(
    "Select Theater",
    theater_ids,
    format_func=format_theater,
)


# Date selection

show_date = st.date_input(
    "Select Show Date",
    value=date.today(),
)


# Prediction

if st.button("Predict Audience"):

    try:

        prediction = predict_audience(
            theater_id,
            show_date,
        )

        st.success(
            f"Predicted audience: {prediction} people"
        )

    except Exception as e:

        st.error(
            f"Prediction failed: {e}"
        )