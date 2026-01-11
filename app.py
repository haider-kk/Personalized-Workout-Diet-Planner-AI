import streamlit as st
from model import get_recommendation

# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="AI Fitness Planner",
    page_icon="💪",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ==============================
# TITLE & INTRO
# ==============================

st.title("💪 Personalized Workout & Diet Planner (AI)")
st.write(
    "An AI-based system that generates personalized workout and diet "
    "recommendations for students."
)

st.divider()

# ==============================
# SIDEBAR INPUTS
# ==============================

st.sidebar.header("🧍 Student Details")

age = st.sidebar.slider("Age", 16, 40, 21)
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
height = st.sidebar.slider("Height (cm)", 140, 200, 170)
weight = st.sidebar.slider("Weight (kg)", 40, 120, 70)

goal = st.sidebar.selectbox(
    "Fitness Goal",
    ["Weight Loss", "Weight Gain", "Maintain"]
)

diet = st.sidebar.selectbox(
    "Diet Preference",
    ["Veg", "Non-Veg"]
)

budget = st.sidebar.selectbox(
    "Budget Level",
    ["Low", "Medium", "High"]
)

place = st.sidebar.selectbox(
    "Workout Place",
    ["Home", "Gym"]
)

get_result = st.sidebar.button("🚀 Get Recommendation")

# ==============================
# MAIN OUTPUT SECTION
# ==============================

if get_result:
    fitness, intensity, calories = get_recommendation(
        age, gender, height, weight,
        goal, diet, budget, place
    )

    st.success("✅ Personalized Recommendation Generated")

    # ==============================
    # AI RESULT
    # ==============================

    st.header("📊 AI Result")
    st.write(f"**Fitness Category:** {fitness}")
    st.write(f"**Workout Intensity:** {intensity}")
    st.write(f"**Daily Calories Required:** {calories} kcal")

    st.divider()

    # ==============================
    # WORKOUT PLAN
    # ==============================

    st.header("🏋️ Workout Plan")

    if intensity == "Low":
        st.write("- 20–30 minutes walking")
        st.write("- Light stretching")
        st.write("- Yoga")
    elif intensity == "Medium":
        st.write("- 30–45 minutes cardio")
        st.write("- Bodyweight exercises")
        st.write("- Basic strength training")
    else:
        st.write("- Strength training (weights)")
        st.write("- HIIT workouts")
        st.write("- Cardio 20–30 minutes")

    st.divider()

    # ==============================
    # DIET PLAN
    # ==============================

    st.header("🥗 Diet Plan (Student Friendly)")
    st.write("**Breakfast:** Oats / Idli / Eggs")
    st.write("**Lunch:** Rice / Chapati + Dal / Vegetables / Protein")
    st.write("**Snacks:** Fruits / Nuts / Boiled peanuts")
    st.write("**Dinner:** Chapati + Sabzi + Light protein")

else:
    st.info("👈 Enter your details in the sidebar and click **Get Recommendation**")