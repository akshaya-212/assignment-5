import json

with open("knowledge_base.json", "r") as file:
    kb = json.load(file)

print("===== SMART AI TRAVEL PLANNER =====")

city = input("Enter City: ")
interest = input("Interest (Historical/Nature/Entertainment): ")
traveler = input("Traveler Type (Student/Family/Solo): ")
budget = int(input("Budget (₹): "))

total_cost = 0

print("\nRecommended Places:")

for place in kb["tourist_places"]:

    if (place["city"].lower() == city.lower() and
        place["category"].lower() == interest.lower()):

        # AI Rules
        if traveler.lower() == "student" and place["cost"] > 500:
            continue

        if total_cost + place["cost"] <= budget:
            print("-", place["name"],
                  "(₹" + str(place["cost"]) + ")")

            total_cost += place["cost"]

print("\nFood Recommendations:")

for food in kb["food"]:

    if food["city"].lower() == city.lower():

        if total_cost + food["cost"] <= budget:

            print("-", food["name"],
                  "(₹" + str(food["cost"]) + ")")

            total_cost += food["cost"]

print("\n----- Personalized Plan -----")

print("Morning   : Visit recommended attractions")
print("Afternoon : Enjoy local food")
print("Evening   : Explore nearby areas")

print("\nEstimated Cost = ₹", total_cost)

print("\nTrip Planned Successfully!")