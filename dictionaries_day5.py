person = {"name": "Ahmed", "skill": "Python", "day": 5}
print(person["name"])
print(person["skill"])
print(f"Day {person['day']}: {person['name']} is learning {person['skill']}")

goal = {"target": "Programming Engineer", "month": 1, "status": "On Track"}
for key, value in goal.items():
    print(f"{key}: {value}")
