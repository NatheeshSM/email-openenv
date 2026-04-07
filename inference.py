import os
import random
from openai import OpenAI

from email_env.environment import EmailEnv
from email_env.tasks import grader

# reproducibility
random.seed(42)

# OpenAI client (required by rules)
client = OpenAI(
    base_url=os.getenv("API_BASE_URL"),
    api_key=os.getenv("HF_TOKEN")
)

MODEL = os.getenv("MODEL_NAME")


def llm_classify(email_text):
    """
    Use LLM to classify email intent.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "Classify email intent into: meeting, spam, urgent, complex, request."},
                {"role": "user", "content": email_text}
            ],
            max_tokens=5,
        )
        return response.choices[0].message.content.strip().lower()
    except Exception:
        # fallback (safe)
        return "request"


def run(level):
    env = EmailEnv(level)
    state = env.reset()

    print("[START]")
    print(f"task={level}")

    steps = 0
    total_reward = 0.0

    # -------------------------
    # STEP 1: classify email
    # -------------------------
    llm_intent = llm_classify(state.email_text)

    action = "classify_email"
    state, reward, done, _ = env.step(action)

    steps += 1
    total_reward += reward

    print("[STEP]")
    print(f"step={steps}")
    print(f"action={action}")
    print(f"reward={reward}")

    # -------------------------
    # STEP 2: decision making
    # -------------------------
    # use environment-detected intent if available, otherwise fallback to LLM
    intent = state.detected_intent if state.detected_intent else llm_intent

    if "meeting" in intent:
        action = "schedule_meeting"
    elif "spam" in intent:
        action = "mark_as_spam"
    elif "complex" in intent:
        action = "escalate"
    elif "urgent" in intent:
        action = "send_reply"
    else:
        action = "send_reply"

    state, reward, done, _ = env.step(action)

    steps += 1
    total_reward += reward

    print("[STEP]")
    print(f"step={steps}")
    print(f"action={action}")
    print(f"reward={reward}")

    # -------------------------
    # FINAL SCORE
    # -------------------------
    score = grader(state.detected_intent, env.true_intent, steps)

    print("[END]")
    print(f"score={score}")
    print(f"total_reward={total_reward}")
    print("")


if __name__ == "__main__":
    for level in ["easy", "medium", "hard"]:
        run(level)