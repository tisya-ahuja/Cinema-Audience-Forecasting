from pathlib import Path

import joblib
import pandas as pd


# Project paths

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = (
    BASE_DIR
    / "model"
    / "cinema_audience_model.pkl"
)

DATASET_DIR = BASE_DIR / "dataset"


# Load model

model = joblib.load(MODEL_PATH)


# Load datasets

booknow_booking = pd.read_csv(
    DATASET_DIR / "booknow_booking.csv",
    parse_dates=[
        "show_datetime",
        "booking_datetime",
    ],
)

booknow_theaters = pd.read_csv(
    DATASET_DIR / "theater_locations.csv"
)

booknow_visits = pd.read_csv(
    DATASET_DIR / "booknow_visits.csv",
    parse_dates=["show_date"],
)

date_info = pd.read_csv(
    DATASET_DIR / "date_info.csv",
    parse_dates=["show_date"],
)


# Prepare dates

booknow_booking["show_date"] = (
    pd.to_datetime(
        booknow_booking["show_datetime"]
    )
    .dt.normalize()
)

booknow_booking["booking_date"] = (
    pd.to_datetime(
        booknow_booking["booking_datetime"]
    )
    .dt.normalize()
)


# Calculate how many days before the show each booking was made

booknow_booking["days_before_show"] = (
    booknow_booking["show_date"]
    - booknow_booking["booking_date"]
).dt.days


booknow_visits["show_date"] = (
    pd.to_datetime(
        booknow_visits["show_date"]
    )
    .dt.normalize()
)


date_info["show_date"] = pd.to_datetime(
    date_info["show_date"]
)


# Booking features

pre_booking = booknow_booking[
    booknow_booking["days_before_show"] > 0
].copy()


booking_agg = (
    pre_booking
    .groupby(
        [
            "book_theater_id",
            "show_date",
        ]
    )
    .agg(
        total_prebooked_tickets=(
            "tickets_booked",
            "sum",
        ),
        num_prebooking_transactions=(
            "tickets_booked",
            "count",
        ),
        avg_tickets_per_trans=(
            "tickets_booked",
            "mean",
        ),
        max_days_advance=(
            "days_before_show",
            "max",
        ),
    )
    .reset_index()
)


# Historical theater features

theater_mean_visits = (
    booknow_visits
    .groupby("book_theater_id")["audience_count"]
    .mean()
    .rename("theater_mean_visits")
)


# Theater information

theater_info = booknow_theaters[
    [
        "book_theater_id",
        "theater_type",
        "theater_area",
        "latitude",
        "longitude",
        "location_name",
    ]
].copy()


theater_info = theater_info.merge(
    theater_mean_visits,
    on="book_theater_id",
    how="left",
)


# Historical theater-type features

visits_with_type = booknow_visits.merge(
    theater_info[
        [
            "book_theater_id",
            "theater_type",
        ]
    ],
    on="book_theater_id",
    how="left",
)


type_mean_visits = (
    visits_with_type
    .groupby("theater_type")["audience_count"]
    .mean()
    .rename("type_mean_visits")
)


# Prediction function

def predict_audience(
    book_theater_id,
    show_date,
):

    show_date = pd.Timestamp(
        show_date
    ).normalize()


    # Find theater

    theater = theater_info[
        theater_info["book_theater_id"]
        == book_theater_id
    ]


    if theater.empty:

        raise ValueError(
            f"Theater '{book_theater_id}' was not found."
        )


    theater = theater.iloc[0]

    theater_type = theater["theater_type"]


    # Date features

    day_of_week = show_date.day_name()


    # Booking features

    booking = booking_agg[
        (
            booking_agg["book_theater_id"]
            == book_theater_id
        )
        &
        (
            booking_agg["show_date"]
            == show_date
        )
    ]


    if booking.empty:

        total_prebooked_tickets = 0

        num_prebooking_transactions = 0

        avg_tickets_per_trans = 0

        max_days_advance = 0


    else:

        booking = booking.iloc[0]

        total_prebooked_tickets = (
            booking["total_prebooked_tickets"]
        )

        num_prebooking_transactions = (
            booking["num_prebooking_transactions"]
        )

        avg_tickets_per_trans = (
            booking["avg_tickets_per_trans"]
        )

        max_days_advance = (
            booking["max_days_advance"]
        )


    # Historical theater average

    theater_mean = theater_mean_visits.get(
        book_theater_id,
        booknow_visits["audience_count"].mean(),
    )


    # Historical theater-type average

    type_mean = type_mean_visits.get(
        theater_type,
        booknow_visits["audience_count"].mean(),
    )


    # Build model input

    input_data = pd.DataFrame(
        [
            {
                "year": show_date.year,

                "month": show_date.month,

                "dayofyear": show_date.dayofyear,

                "weekofyear": int(
                    show_date.isocalendar().week
                ),

                "weekend": int(
                    day_of_week
                    in [
                        "Saturday",
                        "Sunday",
                    ]
                ),

                "total_prebooked_tickets":
                    total_prebooked_tickets,

                "num_prebooking_transactions":
                    num_prebooking_transactions,

                "avg_tickets_per_trans":
                    avg_tickets_per_trans,

                "max_days_advance":
                    max_days_advance,

                "theater_mean_visits":
                    theater_mean,

                "type_mean_visits":
                    type_mean,

                "theater_type":
                    theater_type,

                "day_of_week":
                    day_of_week,
            }
        ]
    )


    # Prediction

    prediction = model.predict(
        input_data
    )


    return max(
        0,
        round(
            float(prediction[0]),
            2,
        ),
    )


# Test

if __name__ == "__main__":

    theater_id = "book_00001"

    date = "2024-02-15"


    prediction = predict_audience(
        theater_id,
        date,
    )


    print(
        f"Theater: {theater_id}"
    )

    print(
        f"Date: {date}"
    )

    print(
        f"Predicted audience: {prediction} people"
    )