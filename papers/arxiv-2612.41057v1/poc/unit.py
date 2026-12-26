import math

def solve(payload):
    if not isinstance(payload, dict):
        raise ValueError("Payload must be a dictionary.")

    required_keys = {"optimizer", "current_theta", "anchor_theta", "gradient", "lr", "beta"}
    if payload.keys() != required_keys:
        raise ValueError("Payload must contain exactly the required keys.")

    optimizer = payload["optimizer"]
    current_theta = payload["current_theta"]
    anchor_theta = payload["anchor_theta"]
    gradient = payload["gradient"]
    lr = payload["lr"]
    beta = payload["beta"]

    if optimizer not in ["npo", "baseline"]:
        raise ValueError("Optimizer must be 'npo' or 'baseline'.")

    if not isinstance(current_theta, list) or not isinstance(anchor_theta, list) or not isinstance(gradient, list):
        raise ValueError("current_theta, anchor_theta, and gradient must be lists.")

    if not (len(current_theta) > 0 and len(current_theta) == len(anchor_theta) and len(current_theta) == len(gradient)):
        raise ValueError("current_theta, anchor_theta, and gradient must be non-empty lists of identical length.")

    if not all(isinstance(x, (int, float)) for x in current_theta + anchor_theta + gradient):
        raise ValueError("Elements of current_theta, anchor_theta, and gradient must be numbers.")

    if not isinstance(lr, (int, float)) or lr <= 0:
        raise ValueError("Learning rate (lr) must be a positive number.")

    if not isinstance(beta, (int, float)) or beta < 0:
        raise ValueError("Beta must be a non-negative number.")

    updated_theta = []
    if optimizer == "baseline":
        for i in range(len(current_theta)):
            updated_val = current_theta[i] + lr * gradient[i]
            updated_theta.append(round(updated_val, 4))
    elif optimizer == "npo":
        for i in range(len(current_theta)):
            updated_val = current_theta[i] + lr * (gradient[i] - beta * (current_theta[i] - anchor_theta[i]))
            updated_theta.append(round(updated_val, 4))

    return {"updated_theta": updated_theta}
