
from datetime import date
from inference import predict_study_need
from utility import evaluate_actions


def get_choice(prompt, choices):

    while True:
        answer = input(prompt).strip().lower()

        for choice in choices:
            if answer == choice.lower():
                return choice

        print("Invalid input. Choose:", "/".join(choices))


def get_exam_proximity():

    while True:
        exam_input = input("Enter exam date (YYYY-MM-DD): ")

        try:
            exam_date = date.fromisoformat(exam_input)
            days_remaining = (exam_date - date.today()).days

            if days_remaining < 0:
                print("Exam date cannot be in the past.")
                continue

            if days_remaining <= 3:
                proximity = "Soon"
            else:
                proximity = "Later"

            return proximity, days_remaining

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")


def collect_student_evidence():

    evidence = {}

    concepts = ["Algebra", "Calculus", "Statistics"]

    for concept in concepts:

        print(f"\n--- {concept} ---")

        difficulty = get_choice(
            "Difficulty (Easy/Hard): ",
            ["Easy", "Hard"]
        )

        mastery = get_choice(
            "Mastery (Low/High/Unknown): ",
            ["Low", "High", "Unknown"]
        )

        evidence[f"{concept}Difficulty"] = difficulty

        # If mastery is unknown, let the Bayesian
        # network estimate it from difficulty.
        if mastery != "Unknown":
            evidence[f"{concept}Mastery"] = mastery

    evidence["StressLevel"] = get_choice(
        "\nCurrent stress level (Low/High): ",
        ["Low", "High"]
    )

    proximity, days_remaining = get_exam_proximity()

    evidence["ExamProximity"] = proximity

    return evidence, days_remaining


def main():

    print("\n================================")
    print("     BAYESIAN STUDY PLANNER")
    print("================================")

    evidence, days_remaining = collect_student_evidence()

    study_need = predict_study_need(evidence)

    best_action, results = evaluate_actions(evidence)

    print("\n===== STUDENT SUMMARY =====")
    print(f"Days until exam: {days_remaining}")
    print(f"Exam proximity: {evidence['ExamProximity']}")
    print(f"Current stress: {evidence['StressLevel']}")

    print("\n===== BAYESIAN INFERENCE =====")
    print(f"Low study need: {study_need['Low']:.2%}")
    print(f"High study need: {study_need['High']:.2%}")

    print("\n===== ACTION EVALUATION =====")

    for action, data in results.items():

        print(f"\n{action}")
        print(f"Duration: {data['hours']} hour(s)")
        print(f"Exam success: {data['p_success']:.2%}")
        print(f"High stress: {data['p_stress']:.2%}")
        print(f"Expected utility: {data['expected_utility']:.2f}")

    selected = results[best_action]

    print("\n===== FINAL RECOMMENDATION =====")
    print(f"Recommended action: {best_action}")
    print(f"Study duration: {selected['hours']} hour(s)")
    print(f"Expected utility: {selected['expected_utility']:.2f}")


if __name__ == "__main__":
    main()
