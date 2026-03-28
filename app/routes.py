import json
import random
import os
from flask import Blueprint, request, render_template

main = Blueprint("main", __name__)

# 🔥 LOAD DATASET SAFELY
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(BASE_DIR, "travel_db_clean.json")

with open(json_path, "r", encoding="utf-8") as file:
    data = json.load(file)

destinations = data.get("destinations", {})


# 🧠 ITINERARY GENERATOR (NEW)
def generate_itinerary(place, days):
    vibe_list = place.get("vibe", [])
    vibe = " ".join(vibe_list).lower()

    templates = {
        "beach": ["Beach hopping", "Water sports", "Sunset chill", "Night party", "Relax"],
        "mountain": ["Sightseeing", "Trekking", "Nature walk", "Local food", "Relax"],
        "city": ["City tour", "Shopping", "Food exploration", "Museums", "Nightlife"],
        "spiritual": ["Temple visit", "Meditation", "Local culture", "Peaceful walk"]
    }

    selected = ["Explore", "Food", "Relax"]

    for key in templates:
        if key in vibe:
            selected = templates[key]
            break

    plan = []

    for i in range(days):
        activity = selected[i % len(selected)]

        plan.append({
            "day": i + 1,
            "activity": activity,
            "budget": place.get("budgetCategory", "Medium")
        })

    return plan

# 🏠 HOME PAGE
@main.route("/")
def home():
    return render_template("index.html")


# ✈️ RESULTS PAGE
@main.route("/results")
def results_page():
    location = request.args.get("location", "").lower().strip()
    days = int(request.args.get("days", 1))
    trip_type = request.args.get("type", "").lower()

    scored_results = []

    for place in destinations.values():
        name = place.get("name", "").lower()
        tags = place.get("tags", [])
        rating = place.get("rating", 0)

        score = 0

        # 📍 Location match
        if location and location in name:
            score += 5

        # 🎭 Trip type
        if trip_type in tags:
            score += 2

        # 🗓️ Days logic
        if days <= 2 and "short trip" in tags:
            score += 1
        elif 3 <= days <= 5 and "weekend" in tags:
            score += 1
        elif days >= 6 and "long trip" in tags:
            score += 1

        # ⭐ rating influence
        score += rating * 0.5

        # 🎲 randomness
        score += random.uniform(0, 1)

        scored_results.append((score, place))

    # 🔥 sort
    scored_results.sort(key=lambda x: x[0], reverse=True)

    # 🎯 get best match
    top_places = [p for score, p in scored_results if score > 0]

    if not top_places:
        top_places = random.sample(list(destinations.values()), min(5, len(destinations)))

    selected_place = top_places[0]  # ⭐ MAIN place

    # 🧠 generate itinerary
    itinerary = generate_itinerary(selected_place, days)

    return render_template(
        "results.html",
        place=selected_place,
        itinerary=itinerary,
        days=days
    )

# 💰 CHEAPER ALTERNATIVES
@main.route("/cheaper")
def cheaper_options():
    current_budget = request.args.get("budget", "").lower()
    trip_type = request.args.get("type", "").lower()

    cheaper_places = []

    budget_order = ["low", "medium", "high"]

    try:
        current_index = budget_order.index(current_budget)
    except:
        current_index = 2  # assume high if unknown

    for place in destinations.values():
        place_budget = place.get("budgetCategory", "").lower()
        tags = place.get("tags", [])

        if place_budget in budget_order:
            if budget_order.index(place_budget) < current_index:
                
                score = 0

                # 🎭 match type
                if trip_type in tags:
                    score += 2

                # ⭐ rating
                score += place.get("rating", 0)

                score += random.uniform(0, 1)

                cheaper_places.append((score, place))

    # 🔥 sort
    cheaper_places.sort(key=lambda x: x[0], reverse=True)

    top = [p for score, p in cheaper_places[:5]]

    return render_template("cheaper.html", places=top)