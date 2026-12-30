
from pathlib import Path

import joblib

from question_processor import process_question
from knowledge import generate_explanation


MODEL_FILE = Path("models/agriwise_classifier.joblib")

CROP_LABELS = {
    "maize": [
        "maize_common_leaf_rust",
        "maize_grey_leaf_spot",
        "maize_turcicum_leaf_blight"
    ],
    "wheat": [
        "wheat_leaf_rust",
        "wheat_stem_rust",
        "wheat_septoria",
        "wheat_stripe_rust"
    ],
    "coffee": [
        "coffee_leaf_rust",
        "coffee_berry_disease"
    ]
}


def load_model():

    if not MODEL_FILE.exists():
        raise FileNotFoundError("Trained model not found.")

    return joblib.load(MODEL_FILE)


def predict_question(question, model):

    processed = process_question(question)

    crop = processed["crop"]

    if crop is None:
        return {
            "status": "missing_crop",
            "message": "Please specify maize, wheat or coffee."
        }

    if processed["needs_symptoms"]:
        return {
            "status": "missing_symptoms",
            "message": "Please describe the symptoms you observe."
        }

    scores = model.predict_proba([question])[0]
    classes = model.classes_

    results = []

    for label, score in zip(classes, scores):

        if label in CROP_LABELS[crop]:
            results.append((label, float(score)))

    total = sum(score for _, score in results)

    if total == 0:
        return {
            "status": "no_prediction",
            "message": "No suitable classification was found."
        }

    results = [
        (label, score / total)
        for label, score in results
    ]

    results.sort(key=lambda item: item[1], reverse=True)

    best_label = results[0][0]

    explanation = generate_explanation(crop, best_label)

    return {
        "status": "success",
        "crop": crop,
        "symptoms": processed["symptoms"],
        "predictions": [
            {
                "problem": label,
                "score": round(score * 100, 2)
            }
            for label, score in results[:3]
        ],
        "explanation": explanation
    }


def main():

    print("\n================================")
    print("          AGRIWISE AI")
    print(" Ethiopian Agricultural Model")
    print("================================")

    model = load_model()

    print("\nTrained model loaded successfully.")
    print("Supported crops: maize, wheat, coffee")

    while True:

        question = input("\nAsk AgriWise (or type exit): ")

        if question.lower().strip() == "exit":
            break

        if not question.strip():
            continue

        result = predict_question(question, model)

        print("\n========== AGRIWISE RESPONSE ==========")

        if result["status"] != "success":
            print(result["message"])
            continue

        print("Crop:", result["crop"])

        print("\nPossible classifications:")

        for prediction in result["predictions"]:
            print(
                prediction["problem"],
                "-",
                prediction["score"], "%"
            )

        info = result["explanation"]

        if info["found"]:

            print("\n--- AGRICULTURAL EXPLANATION ---")

            print("Likely problem:", info["problem"])
            print("Recognized symptoms:", info["symptoms"])
            print("Possible cause:", info["causes"])

            print("\n--- RECOMMENDATIONS ---")
            print(info["management"])

            print("\n--- TREATMENT INFORMATION ---")
            print(info["treatment"])

            print("\nKnowledge source:", info["source"])
            print("Data status:", info["verification"])

        else:
            print("\nNo supporting knowledge record found.")

    print("\nAgriWise session ended.")


if __name__ == "__main__":
    main()
