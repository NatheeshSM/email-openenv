import random
from email_env.models import EmailState
from email_env.rewards import compute_reward
from email_env.tasks import get_task

class EmailEnv:
    def __init__(self, level="easy"):
        self.level = level
        self.current = None
        self.true_intent = None
        self.steps = 0

    def reset(self):
        task = get_task(self.level)
        self.true_intent = task["intent"]
        self.current = EmailState(
            email_text=task["email"],
            sender_type="client",
            priority="high",
        )
        self.steps = 0
        return self.state()

    def state(self):
        return self.current

    def step(self, action):
        self.steps += 1
        done = False

        correct_intent = False
        correct_action = False

        if action == "classify_email":
            self.current.detected_intent = self._predict(self.current.email_text)
            correct_intent = (self.current.detected_intent == self.true_intent)

        elif action == "schedule_meeting":
            correct_action = (self.true_intent == "meeting")
            done = True

        elif action == "send_reply":
            correct_action = (self.true_intent in ["request", "urgent"])
            done = True

        elif action == "mark_as_spam":
            correct_action = (self.true_intent == "spam")
            done = True

        elif action == "escalate":
            correct_action = (self.true_intent == "complex")
            done = True

        self.current.time_elapsed += 1
        self.current.done = done

        reward = compute_reward(correct_intent, correct_action, done)

        return self.state(), reward, done, {}

    def _predict(self, text):
        t = text.lower()
        if "meeting" in t:
            return "meeting"
        if "offer" in t or "free" in t:
            return "spam"
        if "urgent" in t:
            return "urgent"
        if "delay" in t:
            return "complex"
        return "request"