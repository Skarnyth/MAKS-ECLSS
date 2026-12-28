# The main dictionary
craft = {}

# crew size
craft["crew_size"] = int(input("Enter Crew Size >> "))
while craft["crew_size"] < 1:
    craft["crew_size"] = int(input("Enter Crew Size >> "))

# crew activity level
craft["activity_level"] = (input("Enter crew activity level, 1 is for low, 2 is for medium, 3 is for high >> "))
if craft["activity_level"] == int:
    while craft["activity_level"] > 3 or craft["activity_level"] < 1:
        print("too high/too low")
        craft["activity_level"] = int(input("Enter crew activity level, 1 is for low, 2 is for medium, 3 is for high >> "))
else:
    craft["activity_level"] = int(input("Enter crew activity level in number, 1 is for low, 2 is for medium, 3 is for high >> "))

# kgs of food
craft["food"] = int(input("Enter how many kgs of food in the craft >> "))
while craft["food"] < 1:
    craft["food"] = int(input("Enter how many kgs of food in the craft >> "))

# l of liquid water
craft["water"] = int(input("Enter how many l of water in the craft >> "))
while craft["water"] < 1:
    craft["water"] = int(input("Enter how many l of water in the craft >> "))

# O2 in kgs
craft["o2_kg"] = float(input("Enter how many kg of O2 for mission >> "))
while craft["o2_kg"] < 1:
    craft["o2_kg"] = float(input("Enter how many kg of O2 for mission >> "))

# calculates the needed o2
def o2_Needed(crew, activity):
    daily = .5
    act = activity * 2
    return (daily * act) * crew

# calculates the needed food
def food_Needed(crew, activity):
    daily = .9
    act = activity/2
    return (daily * act) * crew

# calculates needed water in liters
def water_Needed(crew, activity):
    daily = 5
    act = activity/3
    return (daily * act) * crew

# checks if the water is enough
def check_water(water, water_needed):
    if water > water_needed:
        return f"more then enough water, which is:", water_needed
    elif water == water_needed:
        return "just enough water."
    else:
        return "Too little water, must recycle urine."

# checks if the food is enough
def check_food(food, food_needed):
    if food > food_needed:
        return f"More then enough food to use, which is:", food_needed
    elif food == food_needed:
        return "Just enough food for the trip."
    else:
        return "Too low food, look for ways to get more."

# checks if the o2 is enough
def check_o2(o2, o2_needed):
    if o2 > o2_needed:
        return f"More then enough O2 to use, which is:", o2_needed
    elif o2 == o2_needed:
        return "just enough O2."
    else:
        return "Too low O2, must refill."

# checks the time till all the supplies finish 
def time_Till_Finish(water, food, o2):
    days_for_water = float(0)
    
    # calculates the time till water finishes    
    while water >= 0:
        days_for_water += 1
        water -= water_Needed(craft["crew_size"], craft["activity_level"])

    days_for_food = float(0)
    # calculates the time till food finishes    
    while food >= 0:
        days_for_food += 1
        food -= food_Needed(craft["crew_size"], craft["activity_level"])
    
    days_for_o2 = float(0)
    # calculates the time till o2 finishes    
    while o2 >= 0:
        days_for_o2 += 1
        o2 -= o2_Needed(craft["crew_size"], craft["activity_level"])

    return (
    f"days for o2: {days_for_o2}, "
    f"days for food: {days_for_food}, "
    f"days for water: {days_for_water}"
)
    
# executes all the functions
def main():
    o2_result = check_o2(
        craft["o2_kg"], o2_Needed(craft["crew_size"], craft["activity_level"])
    )
    food_result = check_food(
        craft["food"], food_Needed(craft["crew_size"], craft["activity_level"])
    )
    water_result = check_water(
        craft["water"], water_Needed(craft["crew_size"], craft["activity_level"])
    )
    time_needed = time_Till_Finish(
        craft["water"], craft["food"], craft["o2_kg"]
    )

    # returns the output
    return (
        f"O2: {o2_result} | Food: {food_result} | Water: {water_result}\n"
        f"{time_needed}"
    )

# prints the results
print(main())

# No AI was used in this project