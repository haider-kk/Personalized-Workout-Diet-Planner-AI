# Personalized Workout and Diet Planner using AI

## Project Overview
This project is an Artificial Intelligence and Machine Learning based system that
generates personalized workout routines and diet plans for students. Unlike
generic fitness applications, this system considers individual attributes such as
age, body measurements, fitness level, and goals to provide practical and
student-friendly recommendations.

---

## Problem Statement
Most fitness applications provide generic workout and diet plans without considering
individual needs, cultural food habits, or available resources. Students require a
system that can generate personalized, practical, and budget-friendly fitness
recommendations using AI.

---

## Domain
Artificial Intelligence & Machine Learning

---

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

---

## Dataset
- A real-world fitness dataset was obtained from **Kaggle**
- The dataset contains body-related attributes such as age, gender, height, weight,
  BMI, and fat percentage
- Since real datasets do not directly match project requirements, **feature
  engineering** was performed to derive:
  - Fitness category
  - Fitness goal
  - Workout intensity
  - Daily calorie requirements
- The final dataset contains 973 records and is used for supervised learning

---

## Machine Learning Model
- Decision Tree Regressor
- Used to predict:
  - Fitness category
  - Workout intensity
  - Daily calorie requirement

---

## Features
- Uses real-world data
- Fitness category prediction
- Workout intensity recommendation
- Daily calorie estimation
- Student-friendly workout plans
- Simple and interactive UI using Streamlit

---

## Project Structure
- `model.py` – Machine learning model and prediction logic
- `app.py` – Streamlit-based user interface
- `dataset.csv` – Final processed real-world dataset
- `prepare_dataset.py` – Dataset preprocessing and feature engineering
- `requirements.txt` – Required Python libraries

---

## How to Run the Project
1. Install required libraries:
pip install -r requirements.txt
2. Run the Streamlit application:
streamlit run app.py 
3. Enter student details in the sidebar to get AI-based recommendations.

---

## Outcome
The system successfully provides personalized workout and diet recommendations
using Machine Learning. The project demonstrates real-world data handling, feature
engineering, supervised learning, and user interaction through a clean interface.

---

## Note
This project is developed for educational and internship purposes only and does not
provide medical advice.