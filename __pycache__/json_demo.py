import json
food_ratings = {"organic dog food": 2, "human food": 10}
json.dumps(food_ratings)
print(food_ratings)


person = {
    "name": "akansha",
    "isTall": True,
    "hobbies":["eating", "sleeping", "traveling"],
    "age": 8,
    "address": {
        "work": None,
        "home": ["India", "Delhi"]
    },
    "friends": [
        {
            "name": "neha",
            "hobbies": ["eating", "sleeping", "reading"]
        },
        {
            "name": "sneha",
            "hobbies": ["running", "swimming"]
        }
    ]
}

with open("hello_person.json", mode="w", encoding="utf-8") as write_files:
    json.dump(person, write_files)