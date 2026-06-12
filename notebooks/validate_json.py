import json

with open("data/intents.json") as f:
    data = json.load(f)

print(len(data["intents"]))