
import pandas as pd
from pathlib import Path

KNOWLEDGE_FILE = Path("data/knowledge_base.csv")


def load_knowledge():

    if not KNOWLEDGE_FILE.exists():
        raise FileNotFoundError("Knowledge database not found.")

    return pd.read_csv(KNOWLEDGE_FILE)


def find_crop_information(crop, problem_label):

    data = load_knowledge()

    results = data[
        (data["crop"] == crop) &
        (data["problem_label"] == problem_label)
    ]

    if results.empty:
        return None

    return results.iloc[0].to_dict()


def generate_explanation(crop, problem_label):

    information = find_crop_information(crop, problem_label)

    if information is None:
        return {
            "found": False,
            "message": "No supporting agricultural information found."
        }

    return {
        "found": True,
        "crop": crop,
        "problem": problem_label.replace("_", " ").title(),
        "symptoms": information["known_symptoms"],
        "causes": information["possible_causes"],
        "management": information["management"],
        "treatment": information["treatment_reference"],
        "source": information["source_id"],
        "verification": information["verification_status"]
    }
