import json
import os

HIGHSCORE_FILE = "highscore.json"

def load_high_score():
    if not os.path.exists(HIGHSCORE_FILE):
        return {"high_score": 0, "player": "N/A"}
    with open(HIGHSCORE_FILE, "r") as f:
        return json.load(f)

def save_high_score(new_score, player_name="Anonymous"):
    data = {"high_score": new_score, "player": player_name}
    with open(HIGHSCORE_FILE, "w") as f:
        json.dump(data, f, indent=4)
