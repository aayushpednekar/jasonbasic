import json
food_ratings = {"organic dog food": 2, "human food": 10}
json_string = json.dumps(food_ratings)
print(json_string)