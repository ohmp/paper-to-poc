import math

def solve(payload):
    """Simulates and evaluates an outcome-gated reward function."""

    required_keys = {"outcome_correct": bool, "coverage_score": float, "evidence_score": float, "step_count": int, "step_penalty": float}
    if not isinstance(payload, dict):
        raise ValueError("Payload must be a JSON object.")
    if set(payload.keys()) != set(required_keys.keys()):
        raise ValueError("Payload must contain exactly the five required keys.")

    outcome_correct = payload["outcome_correct"]
    coverage_score = payload["coverage_score"]
    evidence_score = payload["evidence_score"]
    step_count = payload["step_count"]
    step_penalty = payload["step_penalty"]

    if not isinstance(outcome_correct, bool):
        raise ValueError("outcome_correct must be a boolean.")
    if not isinstance(coverage_score, (int, float)) or not (0 <= coverage_score <= 1):
        raise ValueError("coverage_score must be a number between 0 and 1 inclusive.")
    if not isinstance(evidence_score, (int, float)) or not (0 <= evidence_score <= 1):
        raise ValueError("evidence_score must be a number between 0 and 1 inclusive.")
    if not isinstance(step_count, int) or step_count < 1:
        raise ValueError("step_count must be an integer greater than or equal to 1.")
    if not isinstance(step_penalty, (int, float)) or not (0 <= step_penalty <= 1):
        raise ValueError("step_penalty must be a number between 0 and 1 inclusive.")

    base_reward = 0.0
    if outcome_correct:
        base_reward = coverage_score * evidence_score

    final_reward = base_reward - (step_count * step_penalty)

    # Rounding to four decimal places
    rounded_base_reward = round(base_reward, 4)
    rounded_final_reward = round(final_reward, 4)

    return {
        "gated": outcome_correct,
        "base_reward": rounded_base_reward,
        "final_reward": rounded_final_reward
    }
