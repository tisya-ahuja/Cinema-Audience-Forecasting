# Cinema Audience Forecasting

A machine learning project that predicts the expected audience count for cinema theaters using historical audience visits, advance booking behavior, theater information, and date-related features.

The project covers the complete workflow from data exploration and feature engineering to model training, prediction, and deployment through a Streamlit web application.

## Live Application

[Cinema Audience Forecasting](https://cinema-audience-forecasting-app.streamlit.app/)

The deployed application allows users to:

- Select a cinema theater
- View the theater's location, theater type, and historical average audience
- Select a show date
- Generate an expected audience prediction

## Project Structure

```text
cinema_audience_forecasting/
│
├── app.py
├── predict.py
├── get_locations.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── model/
│   └── cinema_audience_model.pkl
│
├── dataset/
│   ├── booknow_booking.csv
│   ├── booknow_theaters.csv
│   ├── booknow_visits.csv
│   ├── date_info.csv
│   ├── theater_locations.csv
│   │
│   └── other/
│       ├── cinePOS_booking.csv
│       ├── cinePOS_theaters.csv
│       ├── movie_theater_id_relation.csv
│       ├── sample_submission.csv
│       └── submission.csv
│
├── notebooks/
│   └── cinema_audience_forecasting.ipynb
│
└── tests/
    └── test_model.py
````

The virtual environment and Python cache files are excluded from version control through `.gitignore`.

## Dataset

The project uses cinema booking, theater, audience-visit, and date-related data.

### Main datasets

* `booknow_booking.csv` — advance booking information
* `booknow_theaters.csv` — theater information including theater type, area, and coordinates
* `booknow_visits.csv` — historical audience counts
* `date_info.csv` — date-related information
* `theater_locations.csv` — theater information enriched with human-readable location names

Additional supporting datasets are stored in:

```text
dataset/other/
```

These include the CinePOS datasets, theater relationships, and submission files.

## Theater Location Data

The original theater dataset contains latitude and longitude coordinates. To make the theater selection more useful in the Streamlit application, `get_locations.py` converts these coordinates into human-readable location names.

The resulting file is:

```text
dataset/theater_locations.csv
```

The application can therefore display information such as:

```text
Jabalpur, Madhya Pradesh · Drama · Avg. 47 people
```

instead of displaying raw coordinates.

To regenerate the location data:

```powershell
python get_locations.py
```

The location-generation script uses `geopy` for reverse geocoding.

## Feature Engineering

Several features are created from the raw cinema data before prediction.

### Date Features

* Year
* Month
* Day of year
* Week of year
* Weekend indicator
* Day of week

### Booking Features

Advance booking data is aggregated for each theater and show date.

The following features are generated:

* Total prebooked tickets
* Number of prebooking transactions
* Average tickets per transaction
* Maximum number of days in advance

### Historical Theater Features

Historical audience data is used to calculate:

* Mean audience visits for each theater
* Mean audience visits for each theater type

The theater information also includes:

* Theater type
* Theater area
* Latitude
* Longitude
* Human-readable location name

## Machine Learning Model

The trained model is stored in:

```text
model/cinema_audience_model.pkl
```

The saved model is loaded by `predict.py` and used to generate audience predictions from the engineered features.

The project uses an XGBoost regression model together with preprocessing for numerical and categorical features.

## Prediction Workflow

The overall prediction workflow is:

```text
Raw Cinema Data
       │
       ▼
Data Preparation
       │
       ▼
Feature Engineering
       │
       ├── Booking Features
       ├── Theater Features
       └── Date Features
       │
       ▼
Preprocessing
       │
       ▼
XGBoost Regression Model
       │
       ▼
Saved Model (.pkl)
       │
       ▼
predict.py
       │
       ▼
Streamlit Application
```

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/tisya-ahuja/Cinema-Audience-Forecasting.git
cd Cinema-Audience-Forecasting
```

### 2. Create a virtual environment

On Windows:

```powershell
python -m venv venv
```

Activate the environment:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Test the trained model

Run:

```powershell
python tests/test_model.py
```

This verifies that the saved model can be loaded successfully.

### 5. Test a prediction

Run:

```powershell
python predict.py
```

Example output:

```text
Theater: book_00001
Date: 2024-02-15
Predicted audience: 41.65 people
```

### 6. Run the Streamlit application

Run:

```powershell
streamlit run app.py
```

The application will be available locally at:

```text
http://localhost:8501
```

## Streamlit Application

The Streamlit application provides a simple interface for generating cinema audience forecasts.

Users can:

1. Select a theater
2. View useful theater information directly in the selection menu
3. Select a show date
4. Click **Predict Audience**
5. View the predicted audience count

The application uses the prediction logic implemented in `predict.py` and the trained model stored in `model/cinema_audience_model.pkl`.

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* XGBoost
* LightGBM
* Joblib
* Matplotlib
* Seaborn
* Streamlit
* Jupyter Notebook
* Geopy

## Project Notebook

The complete data exploration, feature engineering, experimentation, and model development process is documented in:

```text
notebooks/cinema_audience_forecasting.ipynb
```

The notebook is intentionally retained as part of the project to document the development and experimentation workflow.

## Deployment

The application is deployed using Streamlit Community Cloud.

The main application entry point is:

```text
app.py
```

The application uses the trained model and runtime datasets contained in:

```text
model/
dataset/
```

## Future Improvements

Possible improvements include:

* Adding additional booking and temporal features
* Comparing multiple regression models
* Hyperparameter optimization
* Adding prediction confidence or prediction ranges
* Adding visualizations of historical audience trends
* Allowing users to compare multiple theaters
* Adding model performance metrics to the application
* Improving theater metadata and location presentation

## Author

**Tisya Ahuja**

GitHub: [tisya-ahuja](https://github.com/tisya-ahuja)