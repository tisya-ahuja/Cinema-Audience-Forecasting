# Cinema Audience Forecasting

A machine learning project for forecasting the expected audience count for cinema theaters based on historical theater visits, advance booking behavior, theater information, and date-related features.

The project includes the complete workflow from data exploration and feature engineering to model training and a Streamlit web application for making predictions.

## Live Application

The application [cinema audience forecasting](https://cinema-audience-forecasting-app.streamlit.app/) is built with Streamlit and allows users to:

- Select a cinema theater
- Select a show date
- Generate an expected audience prediction

## Project Structure

```text
cinema_audience_forecasting/
│
├── app.py
├── predict.py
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

## Dataset

The project uses cinema booking, theater, and audience-visit data.

The main datasets used by the prediction application are:

* `booknow_booking.csv` — advance booking information
* `booknow_theaters.csv` — theater information
* `booknow_visits.csv` — historical audience counts
* `date_info.csv` — date-related information

Additional dataset files are stored under `dataset/other/`.

## Feature Engineering

The prediction pipeline creates several features from the raw data.

### Date Features

* Year
* Month
* Day of year
* Week of year
* Weekend indicator
* Day of week

### Booking Features

Advance booking information is aggregated for each theater and show date:

* Total prebooked tickets
* Number of prebooking transactions
* Average tickets per transaction
* Maximum number of days in advance

### Historical Theater Features

Historical audience information is used to calculate:

* Mean audience visits for each theater
* Mean audience visits for each theater type

The theater's:

* Theater type
* Theater area

are also included as categorical features.

## Machine Learning Model

The trained model is stored as:

```text
model/cinema_audience_model.pkl
```

The saved model contains the preprocessing pipeline and trained XGBoost regression model.

The preprocessing pipeline handles numerical and categorical features before generating the final audience prediction.

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/tisya-ahuja/Cinema-Audience-Forecasting.git
cd Cinema-Audience-Forecasting
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
```

Activate it:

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

You should see:

```text
Model loaded successfully!
<class 'sklearn.pipeline.Pipeline'>
```

### 5. Test a prediction

Run:

```powershell
python predict.py
```

Example:

```text
Theater: book_00001
Date: 2024-02-15
Predicted audience: 41.65 people
```

### 6. Run the Streamlit application

```powershell
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## Streamlit Application

The web application provides a simple interface where a user can select:

1. A theater
2. A show date

and receive the predicted audience count.

The application uses the same feature-engineering and trained model pipeline used during development.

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

## Model Pipeline

The overall workflow is:

```text
Raw Cinema Data
       │
       ▼
Data Cleaning
       │
       ▼
Feature Engineering
       │
       ▼
Booking + Theater + Date Features
       │
       ▼
Preprocessing
       │
       ▼
XGBoost Regression Model
       │
       ▼
Saved Pipeline (.pkl)
       │
       ▼
Prediction Function
       │
       ▼
Streamlit Web Application
```

## Project Notebook

The complete analysis, feature engineering, experimentation, and model development process is available in:

```text
notebooks/cinema_audience_forecasting.ipynb
```

The notebook is retained as part of the project to document the model development workflow.

## Deployment

The application can be deployed using Streamlit Community Cloud.

The main Streamlit entry point is:

```text
app.py
```

The deployed application requires the trained model and runtime datasets contained in:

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

## Author

**Tisya Ahuja**

GitHub:
[https://github.com/tisya-ahuja](https://github.com/tisya-ahuja)