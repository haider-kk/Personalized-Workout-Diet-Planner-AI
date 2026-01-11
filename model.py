# ==============================
# IMPORT LIBRARIES
# ==============================

import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor


# ==============================
# LOAD DATASET (REAL DATA)
# ==============================

data = pd.read_csv("dataset.csv")


# ==============================
# ENCODE CATEGORICAL DATA
# ==============================

encoder = LabelEncoder()

categorical_cols = [
    "Gender",
    "Goal",
    "Diet_Type",
    "Budget",
    "Workout_Place",
    "Fitness_Category",
    "Workout_Intensity"
]

for col in categorical_cols:
    data[col] = encoder.fit_transform(data[col])


# ==============================
# SPLIT FEATURES & LABELS
# ==============================

X = data[
    [
        "Age",
        "Gender",
        "Height_cm",
        "Weight_kg",
        "Goal",
        "Diet_Type",
        "Budget",
        "Workout_Place"
    ]
]

y = data[
    [
        "Fitness_Category",
        "Workout_Intensity",
        "Daily_Calories"
    ]
]


# ==============================
# TRAIN-TEST SPLIT
# ==============================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# ==============================
# TRAIN AI MODEL
# ==============================

model = DecisionTreeRegressor(random_state=42)
model.fit(X_train, y_train)


# ==============================
# RECOMMENDATION FUNCTION
# ==============================

def get_recommendation(
    age, gender, height, weight,
    goal, diet, budget, place
):
    # Encoding maps (must match training logic)
    gender_map = {"Male": 1, "Female": 0}
    goal_map = {"Maintain": 0, "Weight Gain": 1, "Weight Loss": 2}
    diet_map = {"Veg": 0, "Non-Veg": 1}
    budget_map = {"Low": 1, "Medium": 2, "High": 0}
    place_map = {"Home": 1, "Gym": 0}

    # Create DataFrame with FEATURE NAMES (fixes warning)
    user_input = pd.DataFrame([{
        "Age": age,
        "Gender": gender_map[gender],
        "Height_cm": height,
        "Weight_kg": weight,
        "Goal": goal_map[goal],
        "Diet_Type": diet_map[diet],
        "Budget": budget_map[budget],
        "Workout_Place": place_map[place]
    }])

    # Predict
    prediction = model.predict(user_input)

    # Decode predictions
    fitness_map = {
        0: "Normal",
        1: "Underweight",
        2: "Overweight",
        3: "Obese"
    }

    intensity_map = {
        0: "Low",
        1: "Medium",
        2: "High"
    }

    fitness = fitness_map[int(prediction[0][0])]
    intensity = intensity_map[int(prediction[0][1])]
    calories = int(prediction[0][2])

    return fitness, intensity, calories


# ==============================
# OPTIONAL TEST BLOCK
# ==============================

if __name__ == "__main__":
    result = get_recommendation(
        22, "Male", 170, 75,
        "Weight Loss", "Non-Veg",
        "Medium", "Gym"
    )
    print(result)