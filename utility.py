
from inference import predict_study_need, inference, scenarios

# Available study actions and their durations
ACTIONS = {
    "Intensive Study": 5,
    "Light Review": 1,
    "Rest Day": 0
}

# P(Exam Success | Action, Study Need)
SUCCESS_PROBABILITIES = {
    "Intensive Study": {"Low": 0.95, "High": 0.85},
    "Light Review": {"Low": 0.90, "High": 0.60},
    "Rest Day": {"Low": 0.85, "High": 0.30}
}

# P(High Stress After Action | Action, Current Stress)
STRESS_PROBABILITIES = {
    "Intensive Study": {"Low": 0.40, "High": 0.90},
    "Light Review": {"Low": 0.15, "High": 0.45},
    "Rest Day": {"Low": 0.05, "High": 0.15}
}

# Utility values
SUCCESS_REWARD = 100
STRESS_PENALTY = 50


def predict_current_stress(evidence):
    # Use the observed stress level if provided
    if "StressLevel" in evidence:
        if evidence["StressLevel"] == "High":
            return {"Low": 0.0, "High": 1.0}
        return {"Low": 1.0, "High": 0.0}

    # Otherwise, infer the probability of current stress
    result = inference.query(
        variables=["StressLevel"],
        evidence=evidence,
        show_progress=False
    )

    return {
        "Low": float(result.get_value(StressLevel="Low")),
        "High": float(result.get_value(StressLevel="High"))
    }


def evaluate_actions(evidence):

    study_need = predict_study_need(evidence)
    current_stress = predict_current_stress(evidence)

    results = {}

    for action, hours in ACTIONS.items():

        # Expected probability of exam success
        p_success = (
            study_need["Low"]
            * SUCCESS_PROBABILITIES[action]["Low"]
            + study_need["High"]
            * SUCCESS_PROBABILITIES[action]["High"]
        )

        # Expected probability of high stress after the action
        p_stress = (
            current_stress["Low"]
            * STRESS_PROBABILITIES[action]["Low"]
            + current_stress["High"]
            * STRESS_PROBABILITIES[action]["High"]
        )

        # Calculate expected utility
        expected_utility = (
            SUCCESS_REWARD * p_success
            - STRESS_PENALTY * p_stress
        )

        results[action] = {
            "hours": hours,
            "p_success": p_success,
            "p_stress": p_stress,
            "expected_utility": expected_utility
        }

    # Select the action with the highest expected utility
    best_action = max(
        results,
        key=lambda action: results[action]["expected_utility"]
    )

    return best_action, results


# Test the decision-making system
if __name__ == "__main__":

    print("\n===== EXPECTED UTILITY TESTS =====")

    for name, evidence in scenarios.items():

        best_action, results = evaluate_actions(evidence)

        print(f"\n{name}")

        for action, data in results.items():

            print(f"\n  {action}")
            print(f"  Duration: {data['hours']} hours")
            print(f"  Exam success: {data['p_success']:.2%}")
            print(f"  High stress: {data['p_stress']:.2%}")
            print(f"  Expected utility: {data['expected_utility']:.2f}")

        print(f"\nRecommended action: {best_action}")
