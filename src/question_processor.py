
import re

CROP_ALIASES = {
    "maize": ["maize", "corn"],
    "wheat": ["wheat"],
    "coffee": ["coffee", "arabica"]
}

SYMPTOM_TERMS = [
    "yellow", "yellowing", "brown", "black", "spots",
    "rotting", "rot", "wilting", "wilt", "dry",
    "drying", "holes", "mold", "mould", "rust",
    "stunted", "dying", "discoloration", "lesions",
    "insects", "damaged", "leaves", "roots",
    "stem", "berries", "fruit"
]

ETHIOPIAN_REGIONS = [
    "oromia", "amhara", "sidama", "somali",
    "afar", "tigray", "gambella", "benishangul-gumuz",
    "central ethiopia", "south ethiopia",
    "addis ababa", "harari", "dire dawa"
]


def process_question(question):
    text = question.lower().strip()
    text = re.sub(r"\s+", " ", text)

    crop_found = None

    for crop, aliases in CROP_ALIASES.items():
        for alias in aliases:
            if re.search(r"\b" + re.escape(alias) + r"\b", text):
                crop_found = crop
                break
        if crop_found:
            break

    symptoms_found = [
        term for term in SYMPTOM_TERMS
        if re.search(r"\b" + re.escape(term) + r"\b", text)
    ]

    region_found = [
        region for region in ETHIOPIAN_REGIONS
        if region in text
    ]

    return {
        "original_question": question,
        "crop": crop_found,
        "symptoms": symptoms_found,
        "region": region_found,
        "needs_crop": crop_found is None,
        "needs_symptoms": len(symptoms_found) == 0
    }


if __name__ == "__main__":
    examples = [
        "Why are my maize leaves turning yellow in Oromia?",
        "My wheat has brown spots on its leaves.",
        "Why are my coffee berries drying?",
        "My plants are not growing properly."
    ]

    for question in examples:
        print("\nQuestion:", question)
        print(process_question(question))
