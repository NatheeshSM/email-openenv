import random

EASY = [
    {"email": "Schedule meeting tomorrow", "intent": "meeting"},
    {"email": "Send me the report", "intent": "request"},
]

MEDIUM = [
    {"email": "Win a free iPhone offer!!!", "intent": "spam"},
    {"email": "Meeting at 3 PM but I am busy", "intent": "meeting"},
]

HARD = [
    {"email": "Urgent client escalation, respond ASAP", "intent": "urgent"},
    {"email": "Project delay, need explanation and reschedule", "intent": "complex"},
]

def get_task(level):
    pool = {"easy": EASY, "medium": MEDIUM, "hard": HARD}[level]
    return random.choice(pool)

def grader(predicted_intent, true_intent, steps):
    # partial credit + efficiency
    intent_score = 1.0 if predicted_intent == true_intent else 0.0
    efficiency = max(0.0, 1.0 - 0.1 * steps)
    return round(0.7 * intent_score + 0.3 * efficiency, 3)