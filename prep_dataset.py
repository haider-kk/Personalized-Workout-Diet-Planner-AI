import pandas as pd

# Load previous step dataset
df = pd.read_csv("step_r8_data.csv")

# ------------------------------
# Derive Goal from Fitness Category
# ------------------------------
def get_goal(category):
    if category == "Underweight":
        return "Weight Gain"
    elif category == "Normal":
        return "Maintain"
    else:
        return "Weight Loss"

df["Goal"] = df["Fitness_Category"].apply(get_goal)

# ------------------------------
# Derive Workout Intensity from Fat Percentage
# ------------------------------
def get_intensity(fat):
    if fat < 18:
        return "Low"
    elif fat <= 25:
        return "Medium"
    else:
        return "High"

df["Workout_Intensity"] = df["Fat_Percentage"].apply(get_intensity)

# ------------------------------
# Estimate Daily Calories
# ------------------------------
def estimate_calories(weight, goal):
    calories = 22 * weight
    if goal == "Weight Gain":
        calories += 300
    elif goal == "Weight Loss":
        calories -= 300
    return int(calories)

df["Daily_Calories"] = df.apply(
    lambda x: estimate_calories(x["Weight (kg)"], x["Goal"]),
    axis=1
)

# ------------------------------
# Add default columns
# ------------------------------
df["Diet_Type"] = "Non-Veg"
df["Budget"] = "Medium"
df["Workout_Place"] = "Gym"

# ------------------------------
# Final column selection (MATCHES ML CODE)
# ------------------------------
final_df = df[
    [
        "Age",
        "Gender",
        "Height_cm",
        "Weight (kg)",
        "Goal",
        "Diet_Type",
        "Budget",
        "Workout_Place",
        "Fitness_Category",
        "Workout_Intensity",
        "Daily_Calories"
    ]
]

# Rename columns to EXACT match
final_df = final_df.rename(columns={
    "Weight (kg)": "Weight_kg"
})

# Preview
print(final_df.head())

# Save FINAL dataset
final_df.to_csv("dataset.csv", index=False)

print("\n✅ FINAL real dataset saved as dataset.csv")