import json

def solve(payload):
    if not isinstance(payload, dict):
        raise ValueError("Payload must be a JSON object.")

    required_keys = {'text', 'skills', 'dense_matches', 'ground_truth'}
    if set(payload.keys()) != required_keys:
        raise ValueError("Payload must contain only the specified keys.")

    text = payload['text']
    skills = payload['skills']
    dense_matches = payload['dense_matches']
    ground_truth = payload['ground_truth']

    if not isinstance(text, str):
        raise ValueError("'text' must be a string.")
    if not isinstance(skills, list) or not all(isinstance(s, str) for s in skills):
        raise ValueError("'skills' must be a list of strings.")
    if not isinstance(dense_matches, list) or not all(isinstance(s, str) for s in dense_matches):
        raise ValueError("'dense_matches' must be a list of strings.")
    if not isinstance(ground_truth, list) or not all(isinstance(s, str) for s in ground_truth):
        raise ValueError("'ground_truth' must be a list of strings.")

    if not ground_truth:
        raise ValueError("'ground_truth' must not be empty.")
    if any(not s for s in skills):
        raise ValueError("Elements of 'skills' must be non-empty strings.")
    if any(not s for s in ground_truth):
        raise ValueError("Elements of 'ground_truth' must be non-empty strings.")

    def calculate_f1(predictions, ground_truth_set):
        true_positives = len(predictions.intersection(ground_truth_set))
        num_predictions = len(predictions)
        num_ground_truth = len(ground_truth_set)

        if num_predictions == 0 or num_ground_truth == 0:
            return 0.0

        precision = true_positives / num_predictions
        recall = true_positives / num_ground_truth

        if precision + recall == 0:
            return 0.0
        else:
            return (2 * precision * recall) / (precision + recall)

    lexical_predictions = set()
    for skill in skills:
        if skill in text:
            lexical_predictions.add(skill)

    ground_truth_set = set(ground_truth)
    dense_predictions_set = set(dense_matches)

    lexical_f1 = round(calculate_f1(lexical_predictions, ground_truth_set), 4)
    dense_f1 = round(calculate_f1(dense_predictions_set, ground_truth_set), 4)

    dense_won = dense_f1 > lexical_f1

    return {
        'lexical_f1': lexical_f1,
        'dense_f1': dense_f1,
        'dense_won': dense_won
    }
