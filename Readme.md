# 📈 Sales Forecasting using Random Forest (Time Series)

This project is an **end-to-end time series sales forecasting system** built using **Random Forest regression**.  
It converts time-series data into a supervised machine learning problem using **lag features, rolling averages, calendar features, and holiday effects**, and deploys the trained model as an **interactive Streamlit web application**.

---

## 🔍 Problem Statement
Accurately forecast daily sales by leveraging historical sales data along with:
- Calendar information (day, month, week)
- Holiday effects
- Past sales trends

This helps businesses in **inventory planning, demand forecasting, and decision-making**.

---

## 📂 Dataset Used
The project uses real retail data from Kaggle:
- `train.csv` → Daily sales data
- `stores.csv` → Store metadata
- `holidays_events.csv` → Holiday and event information

---

## 🛠️ Tech Stack
- **Python**
- **Pandas & NumPy** – Data manipulation
- **Scikit-learn** – Random Forest regression
- **Streamlit** – Model deployment (web app)
- **Pickle** – Model serialization

---

## ⚙️ Feature Engineering
The following features were created:
- **Lag features**: `lag_1`, `lag_7`, `lag_14`
- **Rolling averages**: `roll_7`, `roll_14`
- **Calendar features**: `dayofweek`, `month`, `weekofyear`
- **Holiday indicator**: `is_holiday`

These features help the model capture **temporal patterns and seasonality**.

---

## 🤖 Model Training
- Algorithm used: **Random Forest Regressor**
- Train-test split done using `train_test_split` with `shuffle=False` to avoid data leakage
- Evaluation metrics:
  - MAE (Mean Absolute Error)

---

## 🚀 Deployment
The trained model is deployed using **Streamlit**, allowing users to:
- Enter past sales and calendar values
- Get real-time sales predictions via a web interface

---
Author
Divyansh Panwar