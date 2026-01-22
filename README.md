# COVID-19 Data Analysis & Prediction Project

A comprehensive data science project analyzing COVID-19 trends for India (or any country), featuring exploratory data analysis, time series forecasting, and interactive visualizations.

## 📋 Project Overview

This project provides:
- **Data Collection**: Automated download of COVID-19 data from Our World in Data
- **Exploratory Data Analysis (EDA)**: Comprehensive analysis with visualizations
- **Prediction Models**: Time series forecasting using Facebook Prophet
- **Interactive Dashboard**: HTML dashboard with key metrics and trends

## 🎯 Features

- ✅ Real-time data fetching from reliable sources
- ✅ Statistical analysis of cases, deaths, and vaccinations
- ✅ Wave/peak detection and analysis
- ✅ Moving averages and trend analysis
- ✅ Vaccination progress tracking
- ✅ Correlation analysis between metrics
- ✅ Future case predictions with Prophet model
- ✅ Interactive Plotly visualizations

## 📁 Project Structure

```
data_scient_project/
├── data/                       # COVID-19 datasets
│   ├── covid_full_data.csv    # Full global dataset
│   └── covid_india_data.csv   # Country-specific data
├── notebooks/                  # Jupyter notebooks
│   └── covid_eda.ipynb        # Exploratory Data Analysis
├── src/                        # Source code
│   ├── data_collector.py      # Data collection script
│   ├── predictor.py           # Prediction models
│   └── dashboard.py           # Interactive dashboard
├── models/                     # Saved models
│   └── prophet_model_*.pkl    # Trained Prophet models
├── visualizations/             # Generated plots
│   ├── *_forecast.png         # Forecast plots
│   ├── *_components.png       # Trend components
│   └── *_dashboard.html       # Interactive dashboard
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd /Users/ganesh.chothve/my_apps/data_scient_project
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

## 📊 Usage

### Step 1: Collect Data

Download the latest COVID-19 data:

```bash
python src/data_collector.py
```

This will:
- Download global COVID-19 data from Our World in Data
- Filter data for India (or your chosen country)
- Save datasets to the `data/` folder

### Step 2: Exploratory Data Analysis

Open the Jupyter notebook for interactive analysis:

```bash
jupyter notebook notebooks/covid_eda.ipynb
```

The notebook includes:
- Data loading and preprocessing
- Statistical analysis
- Time series visualizations
- Wave analysis
- Vaccination progress
- Correlation analysis
- Comprehensive dashboard

### Step 3: Run Predictions

Train the Prophet model and generate forecasts:

```bash
python src/predictor.py
```

This will:
- Train a time series forecasting model
- Generate 30-day predictions
- Create forecast visualizations
- Evaluate model performance
- Save model and plots

### Step 4: Create Interactive Dashboard

Generate an interactive HTML dashboard:

```bash
python src/dashboard.py
```

Open the generated HTML file in your browser to explore the interactive dashboard.

## 🔧 Customization

### Change Country

To analyze a different country, modify the `country` parameter in the scripts:

**In `data_collector.py`**:
```python
collector = CovidDataCollector(country='United States')  # Change 'India' to your country
```

**In `predictor.py`**:
```python
predictor = CovidPredictor(country='United States')
```

**In `dashboard.py`**:
```python
dashboard = CovidDashboard(country='United States')
```

### Adjust Prediction Period

In `predictor.py`, change the `days_ahead` parameter:
```python
forecast = predictor.predict(days_ahead=60)  # Predict 60 days instead of 30
```

### Modify Model Parameters

In `predictor.py`, adjust Prophet model parameters:
```python
self.model = Prophet(
    changepoint_prior_scale=0.1,  # Increase for more flexible trend
    seasonality_prior_scale=15,    # Adjust seasonal strength
    weekly_seasonality=True,
    yearly_seasonality=True
)
```

## 📈 Key Metrics Analyzed

- **Cases**: Total cases, daily new cases, 7-day/30-day averages
- **Deaths**: Total deaths, daily deaths, case fatality rate
- **Vaccinations**: Total doses, fully vaccinated, vaccination coverage
- **Trends**: Wave detection, peak analysis, moving averages
- **Predictions**: Future case forecasts with confidence intervals

## 🛠️ Technologies Used

- **Python 3.x**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib & Seaborn**: Static visualizations
- **Plotly**: Interactive visualizations
- **Prophet**: Time series forecasting
- **Jupyter**: Interactive notebooks

## 📚 Data Source

Data is sourced from **Our World in Data** (OWID), which aggregates COVID-19 data from:
- Johns Hopkins University
- World Health Organization (WHO)
- Official government reports

Repository: https://github.com/owid/covid-19-data

## 📝 Project Highlights for Resume

When adding this to your resume, highlight:
- ✅ **Data Collection & ETL**: Automated data pipeline from public APIs
- ✅ **Statistical Analysis**: Comprehensive EDA with 100+ data points
- ✅ **Machine Learning**: Time series forecasting with Prophet
- ✅ **Data Visualization**: Interactive dashboards with Plotly
- ✅ **Python Proficiency**: OOP design, pandas, numpy, matplotlib
- ✅ **Real-world Application**: Analyzing actual pandemic data

## 🎓 Learning Outcomes

This project demonstrates:
1. Data collection from public APIs
2. Data cleaning and preprocessing
3. Exploratory data analysis
4. Statistical analysis and hypothesis testing
5. Time series analysis and forecasting
6. Data visualization (static and interactive)
7. Model evaluation and validation
8. Project organization and documentation

## 🔮 Future Enhancements

Potential improvements:
- [ ] Add comparison between multiple countries
- [ ] Implement ARIMA/LSTM models alongside Prophet
- [ ] Create real-time streaming dashboard
- [ ] Add demographic analysis (age groups, regions)
- [ ] Integrate more data sources (mobility, testing)
- [ ] Deploy dashboard as web application
- [ ] Add machine learning classification models

## 📧 Contact

**Ganesh Chothve**
- Project: COVID-19 Data Analysis & Prediction
- Location: `/Users/ganesh.chothve/my_apps/data_scient_project`

## 📄 License

This project is for educational purposes. Data is subject to the terms of use of Our World in Data.

## 🙏 Acknowledgments

- Our World in Data for providing comprehensive COVID-19 datasets
- Facebook Prophet team for the forecasting library
- The open-source community for excellent Python libraries

---

**Note**: This project is designed for college submission and resume purposes. Feel free to customize, extend, and improve it based on your requirements!
