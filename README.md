# Video Game Sales Prediction using Random Forest Regressor

## Project Overview

This project predicts global video game sales using Random Forest Regressor.

The model predicts estimated worldwide sales based on game platform, genre, publisher, and regional sales.

---

## Dataset

Video Game Sales Dataset

Target:

Global_Sales

Features:

- Platform
- Year
- Genre
- Publisher
- NA_Sales
- EU_Sales
- JP_Sales
- Other_Sales

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

## Workflow

1. Data preprocessing
2. Missing value handling
3. Label encoding
4. Train-test split
5. Random Forest Regressor
6. Prediction
7. R² evaluation
8. Save model
9. Streamlit deployment

---

## Evaluation Metrics

- Mean Squared Error
- R² Score

---

## Run Project

Install:

pip install -r requirements.txt

Run:

streamlit run app.py

---

## Project Structure

VideoGameSales/

├── vgsales.csv  
├── notebook.ipynb  
├── model.pkl  
├── app.py  
├── requirements.txt  
└── README.md