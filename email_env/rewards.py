def compute_reward(correct_intent, correct_action, done, step_penalty=0.1):
    reward = 0.0

    # partial signals
    reward += 0.5 if correct_intent else -0.25
    reward += 1.0 if correct_action else -0.5

    # time penalty
    reward -= step_penalty

    # completion bonus
    if done:
        reward += 2.0

    return reward