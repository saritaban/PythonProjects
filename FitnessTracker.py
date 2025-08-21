import random

def calculate_bmi(weight, height):
    return round(weight / ((height / 100) ** 2), 2)

def calculate_calories(weight, height, age, gender, activity_level):
    # Mifflin-St Jeor Equation
    if gender.lower() == "male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    activity_multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very active": 1.9
    }

    return round(bmr * activity_multipliers.get(activity_level.lower(), 1.2))

# Meal plans database
MEAL_PLANS = {
    "indian": {
        "low": [
            ["Vegetable upma + 1 glass buttermilk",
             "Dal, 1 roti, mixed veg curry, cucumber salad",
             "Roasted chana + 1 fruit",
             "Khichdi with curd + sautéed spinach"],
            ["Idli with sambhar",
             "Vegetable curry + 1 roti",
             "Buttermilk + peanuts",
             "Veg pulao with salad"]
        ],
        "medium": [
            ["Poha with peanuts + milk",
             "Rajma curry, 2 rotis, salad",
             "Fruit chaat",
             "Vegetable pulao + dal tadka"],
            ["Stuffed paratha + curd",
             "Chole + rice + salad",
             "Banana shake",
             "Paneer bhurji + 2 rotis"]
        ],
        "high": [
            ["Paratha with curd + fruit",
             "Chole, 2 rotis, rice, salad",
             "Sprouts chaat",
             "Paneer curry, 2 rotis, sabzi, salad"],
            ["Masala dosa + chutney",
             "Vegetable biryani + raita",
             "Nuts + dried fruit",
             "Palak paneer + 2 rotis"]
        ]
    },
    "general": {
        "low": [
            ["Oatmeal with almond milk, chia seeds, banana",
             "Lentil soup with bread + salad",
             "Apple with peanut butter",
             "Stir-fried tofu + brown rice"]
        ],
        "medium": [
            ["Greek yogurt with berries & granola",
             "Chickpea salad wrap + hummus",
             "Smoothie with spinach & mango",
             "Whole wheat pasta with tomato-basil sauce"]
        ],
        "high": [
            ["Veggie omelet + toast",
             "Quinoa bowl with black beans & avocado",
             "Trail mix",
             "Paneer curry + rice + broccoli"]
        ]
    }
}

# Workout plans database
WORKOUTS = {
    "underweight": [
        "30 min yoga flow + 20 min light strength training",
        "Brisk walk 20 min + core exercises",
        "Stretching + bodyweight squats/pushups"
    ],
    "healthy": [
        "30 min jogging + 15 min strength training",
        "HIIT workout (20 min) + stretching",
        "40 min brisk walk + yoga"
    ],
    "overweight": [
        "30 min brisk walk + light resistance band training",
        "20 min cycling + 15 min yoga",
        "Bodyweight circuit (squats, pushups, planks) + stretching"
    ],
    "obese": [
        "20 min walking + chair yoga",
        "Gentle stretching + resistance band exercises",
        "Water aerobics (if available) or 30 min light walk"
    ]
}

def get_plan_level(calories):
    if calories < 1600:
        return "low"
    elif calories < 2000:
        return "medium"
    else:
        return "high"

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "healthy"
    elif bmi < 30:
        return "overweight"
    else:
        return "obese"

def suggest_weekly_plan(calories, bmi, style="general"):
    style = style.lower()
    level = get_plan_level(calories)
    meals = MEAL_PLANS.get(style, MEAL_PLANS["general"])[level]
    workout_category = get_bmi_category(bmi)
    workouts = WORKOUTS[workout_category]

    week_plan = []
    for day in range(7):
        meal_choice = random.choice(meals)
        workout_choice = random.choice(workouts)
        week_plan.append((meal_choice, workout_choice))
    return week_plan

def main():
    print("🏋️ Fitness & Nutrition Tracker")
    print("-" * 40)

    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    gender = input("Enter your gender (Male/Female): ")
    height = float(input("Enter your height (cm): "))
    weight = float(input("Enter your weight (kg): "))
    activity = input("Enter your activity level (sedentary, light, moderate, active, very active): ")
    style = input("Choose meal style (Indian, General): ")

    bmi = calculate_bmi(weight, height)
    calories = calculate_calories(weight, height, age, gender, activity)

    print("\n📊 Results for", name)
    print(f"BMI: {bmi}")
    print(f"Daily Calorie Needs: {calories} kcal")

    if bmi < 18.5:
        print("⚠️ You are underweight. Consider a nutrient-rich diet.")
    elif 18.5 <= bmi < 25:
        print("✅ You are in the healthy weight range!")
    elif 25 <= bmi < 30:
        print("ℹ️ You are overweight. Regular exercise is recommended.")
    else:
        print("❌ You are obese. Please consult a healthcare provider.")

    print(f"\n🥗 Your 7-Day {style.capitalize()} Meal + Workout Plan:")
    plan = suggest_weekly_plan(calories, bmi, style)

    for i, (meals, workout) in enumerate(plan, start=1):
        print(f"\n📅 Day {i}:")
        print(f"   🥣 Breakfast: {meals[0]}")
        print(f"   🥗 Lunch: {meals[1]}")
        print(f"   🍎 Snack: {meals[2]}")
        print(f"   🍛 Dinner: {meals[3]}")
        print(f"   🏃 Workout: {workout}")

if __name__ == "__main__":
    main()
