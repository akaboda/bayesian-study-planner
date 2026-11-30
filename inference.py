from bayesian_model import model

import warnings

warnings.filterwarnings(
    "ignore",
    category=FutureWarning,
    module=r"pgmpy\.estimators(\..*)?"
)
from pgmpy.inference import VariableElimination

inference = VariableElimination(model)

def predict_study_need(evidence):
    result = inference.query(
        variables=["StudyNeed"],
        evidence=evidence,
        show_progress=False
    )

    return {
        "Low": float(result.get_value(StudyNeed="Low")),
        "High": float(result.get_value(StudyNeed="High"))
    }

# Different student situations to test our Bayesian network
scenarios = {
    "Scenario 1 - Struggling student": {
        "AlgebraMastery": "Low",
        "ExamProximity": "Soon",
        "StressLevel": "High"
    },

    "Scenario 2 - Well-prepared student": {
        "AlgebraMastery": "High",
        "CalculusMastery": "High",
        "StatisticsMastery": "High",
        "ExamProximity": "Later",
        "StressLevel": "Low"
    },

    "Scenario 3 - Exam approaching": {
        "AlgebraMastery": "High",
        "CalculusMastery": "High",
        "StatisticsMastery": "High",
        "ExamProximity": "Soon",
        "StressLevel": "Low"
    },

    "Scenario 4 - Low mastery in all subjects": {
        "AlgebraMastery": "Low",
        "CalculusMastery": "Low",
        "StatisticsMastery": "Low",
        "ExamProximity": "Later",
        "StressLevel": "Low"
    },

    "Scenario 5 - High stress": {
        "AlgebraMastery": "High",
        "CalculusMastery": "High",
        "StatisticsMastery": "High",
        "ExamProximity": "Later",
        "StressLevel": "High"
    },

    "Scenario 6 - Difficult concepts": {
        "AlgebraDifficulty": "Hard",
        "CalculusDifficulty": "Hard",
        "StatisticsDifficulty": "Hard",
        "ExamProximity": "Soon",
        "StressLevel": "High"
    },

    "Scenario 7 - Easy concepts": {
        "AlgebraDifficulty": "Easy",
        "CalculusDifficulty": "Easy",
        "StatisticsDifficulty": "Easy",
        "ExamProximity": "Later",
        "StressLevel": "Low"
    }
}

if __name__ == "__main__":

    print("\n===== BAYESIAN INFERENCE SCENARIO TESTS =====")

    for name, evidence in scenarios.items():

        result = predict_study_need(evidence)

        p_low = result["Low"]
        p_high = result["High"]

        print(f"\n{name}")
        print(f"P(StudyNeed = Low):  {p_low:.4f}")
        print(f"P(StudyNeed = High): {p_high:.4f}")
        print(f"Total probability:   {p_low + p_high:.4f}")