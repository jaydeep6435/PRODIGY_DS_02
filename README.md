# PRODIGY_DS_02 – Titanic Data Cleaning & Exploratory Data Analysis

## Project Description

This project is part of the Prodigy InfoTech Data Science Internship Task 02.  
The objective of this task is to perform data cleaning and exploratory data analysis on the Titanic dataset to identify patterns and relationships between variables.

---

## Dataset

Titanic dataset (train.csv) obtained from Kaggle Titanic Competition.

---

## Data Cleaning

- Filled missing Age values using mean
- Filled missing Embarked values using mode
- Dropped Cabin column due to missing values

---

## Exploratory Data Analysis

Visualizations performed:

- Survival Count  
  ![Survival Count](images/survival_count.png)
- Gender vs Survival  
  ![Gender vs Survival](images/gender_vs_survival.png)
- Passenger Class vs Survival  
  ![Passenger Class vs Survival](images/class_vs_survival.png)
- Age vs Survival  
  ![Age vs Survival](images/age_vs_survival.png)
- Fare vs Survival  
  ![Fare vs Survival](images/fare_vs_survival.png)
- Siblings/Spouses vs Survival  
  ![Siblings/Spouses vs Survival](images/sibsp_vs_survival.png)
- Age Distribution  
  ![Age Distribution](images/age_distribution.png)
- Sex Distribution  
  ![Sex Distribution](images/sex_distribution.png)

---

## Key Insights

- Females had higher survival rates
- First class passengers survived more
- Higher fare increased survival probability
- Younger passengers survived slightly more
- Passengers traveling alone survived less

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## Project Structure

```
PRODIGY_DS_02
├── images/
├── titanic_eda.py
├── requirements.txt
└── README.md
```

---

## How to Run

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Place `train.csv` in the repo root (not committed by default).

3. Run:

   ```bash
   python titanic_eda.py
   ```
