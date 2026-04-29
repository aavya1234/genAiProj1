import json
from datetime import datetime

FILE = "data.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_feedback(question, response, rating):
    data = load_data()

    entry = {
        "question": question,
        "response": response,
        "rating": rating,
        "timestamp": str(datetime.now())
    }

    data.append(entry)

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


# Handling noisy / biased feedback
def clean_feedback(data):
    if not data:
        return data

    ratings = [d["rating"] for d in data]
    avg = sum(ratings) / len(ratings)

    # Remove outliers (ratings too far from average)
    cleaned = [
        d for d in data
        if abs(d["rating"] - avg) <= 2
    ]

    return cleaned