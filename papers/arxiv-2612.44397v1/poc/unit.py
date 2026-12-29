import json

def solve(payload):
    if not isinstance(payload, dict):
        raise ValueError("Payload must be a JSON object.")

    required_keys = {'steps', 'base_acc', 'sft_rate', 'opd_rate'}
    if not required_keys.issubset(payload.keys()):
        raise ValueError("Missing keys in payload.")
    if len(payload) != len(required_keys):
        raise ValueError("Extra keys found in payload.")

    steps = payload['steps']
    base_acc = payload['base_acc']
    sft_rate = payload['sft_rate']
    opd_rate = payload['opd_rate']

    if not isinstance(steps, int) or steps < 3:
        raise ValueError("Steps must be an integer greater than or equal to 3.")

    for key in ['base_acc', 'sft_rate', 'opd_rate']:
        if not isinstance(payload[key], (int, float)) or isinstance(payload[key], bool):
            raise ValueError(f"{key} must be a number and not a boolean.")
        if not (0.0 <= payload[key] <= 1.0):
            raise ValueError(f"{key} must be between 0.0 and 1.0 inclusive.")

    sft_acc = base_acc + (1.0 - base_acc) * sft_rate * 0.5
    final_acc = sft_acc + (1.0 - sft_acc) * opd_rate * (1.0 - 1.0 / steps)

    return {
        'sft_acc': round(sft_acc, 4),
        'final_acc': round(final_acc, 4)
    }