
import csv
from pathlib import Path

examples = [
    # MAIZE: Grey leaf spot
    ("maize", "maize_grey_leaf_spot", "MAIZE001",
     "My maize leaves have long yellow and brown streaks.",
     "long yellow and brown streaks"),
    ("maize", "maize_grey_leaf_spot", "MAIZE001",
     "Yellow-brown elongated streaks are appearing on my corn leaves.",
     "yellow brown elongated streaks"),
    ("maize", "maize_grey_leaf_spot", "MAIZE001",
     "My maize has long streak-like marks on its leaves.",
     "long streak like marks"),
    ("maize", "maize_grey_leaf_spot", "MAIZE001",
     "Why are long yellow and brown stripes appearing on my maize leaves?",
     "yellow brown stripes"),

    # MAIZE: Common leaf rust
    ("maize", "maize_common_leaf_rust", "MAIZE001",
     "Many small brown spots are scattered over my maize leaves.",
     "small scattered brown spots"),
    ("maize", "maize_common_leaf_rust", "MAIZE001",
     "Small brown dots have appeared all over my corn leaves.",
     "small brown dots"),
    ("maize", "maize_common_leaf_rust", "MAIZE001",
     "My maize leaves have lots of tiny brown spots.",
     "tiny brown spots"),
    ("maize", "maize_common_leaf_rust", "MAIZE001",
     "Why are there many little brown marks on my maize foliage?",
     "many little brown marks"),

    # MAIZE: Turcicum leaf blight
    ("maize", "maize_turcicum_leaf_blight", "MAIZE001",
     "Long brown lesions are appearing on my maize leaves.",
     "long brown lesions"),
    ("maize", "maize_turcicum_leaf_blight", "MAIZE001",
     "My corn leaves have long brown damaged areas.",
     "long brown damaged areas"),
    ("maize", "maize_turcicum_leaf_blight", "MAIZE001",
     "I see elongated brown marks on my maize leaves.",
     "elongated brown marks"),
    ("maize", "maize_turcicum_leaf_blight", "MAIZE001",
     "What causes long brown patches on maize foliage?",
     "long brown patches"),

    # WHEAT: Leaf rust
    ("wheat", "wheat_leaf_rust", "WHEAT001",
     "My wheat leaves have small orange-brown spots.",
     "small orange brown spots"),
    ("wheat", "wheat_leaf_rust", "WHEAT001",
     "Orange brown blister-like marks are appearing on wheat leaves.",
     "orange brown blister like marks"),
    ("wheat", "wheat_leaf_rust", "WHEAT001",
     "There are small round rust-colored marks on my wheat.",
     "small round rust colored marks"),
    ("wheat", "wheat_leaf_rust", "WHEAT001",
     "Why do my wheat leaves have tiny orange-brown lesions?",
     "tiny orange brown lesions"),

    # WHEAT: Stem rust
    ("wheat", "wheat_stem_rust", "WHEAT001",
     "My wheat stems have elongated reddish-brown blister-like lesions.",
     "elongated reddish brown lesions on stems"),
    ("wheat", "wheat_stem_rust", "WHEAT001",
     "Reddish brown rust marks are appearing on wheat stems.",
     "reddish brown rust marks on stems"),
    ("wheat", "wheat_stem_rust", "WHEAT001",
     "I see long rust-colored lesions on wheat stems and leaves.",
     "long rust colored lesions"),
    ("wheat", "wheat_stem_rust", "WHEAT001",
     "The wheat stem has elongated brown blister-like damage.",
     "elongated brown blister like damage"),

    # WHEAT: Septoria tritici blotch
    ("wheat", "wheat_septoria", "WHEAT001",
     "My wheat leaves have long tan lesions with yellow edges.",
     "tan elongated lesions yellow margins"),
    ("wheat", "wheat_septoria", "WHEAT001",
     "There are elongated pale brown patches on my wheat leaves.",
     "elongated pale brown patches"),
    ("wheat", "wheat_septoria", "WHEAT001",
     "I see dark tiny structures inside tan spots on wheat leaves.",
     "dark structures inside tan spots"),
    ("wheat", "wheat_septoria", "WHEAT001",
     "Why are tan elongated spots with dark dots appearing on wheat?",
     "tan elongated spots dark dots"),

    # WHEAT: Stripe rust
    ("wheat", "wheat_stripe_rust", "WHEAT001",
     "Yellow blister-like marks are arranged in stripes on wheat leaves.",
     "yellow blister like stripes"),
    ("wheat", "wheat_stripe_rust", "WHEAT001",
     "My wheat leaves have yellow rust lines running along them.",
     "yellow rust lines"),
    ("wheat", "wheat_stripe_rust", "WHEAT001",
     "There are rows of yellow rust spots on my wheat leaves.",
     "rows of yellow rust spots"),
    ("wheat", "wheat_stripe_rust", "WHEAT001",
     "Why are yellow stripe-shaped lesions appearing on wheat?",
     "yellow stripe shaped lesions"),

    # COFFEE: Leaf rust
    ("coffee", "coffee_leaf_rust", "COFFEE001",
     "My coffee leaves have orange powder underneath.",
     "orange powder on underside of leaves"),
    ("coffee", "coffee_leaf_rust", "COFFEE001",
     "There are orange powdery spots under my coffee leaves.",
     "orange powdery spots underneath leaves"),
    ("coffee", "coffee_leaf_rust", "COFFEE001",
     "The underside of my coffee leaves has orange spores.",
     "orange spores underneath leaves"),
    ("coffee", "coffee_leaf_rust", "COFFEE001",
     "Why are orange powder-like patches appearing below coffee leaves?",
     "orange powder like patches below leaves"),

    # COFFEE: Berry disease
    ("coffee", "coffee_berry_disease", "COFFEE001",
     "My young coffee berries have black sunken spots.",
     "black sunken spots on young berries"),
    ("coffee", "coffee_berry_disease", "COFFEE001",
     "Dark sunken lesions are appearing on green coffee berries.",
     "dark sunken lesions on green berries"),
    ("coffee", "coffee_berry_disease", "COFFEE001",
     "Some of my coffee cherries have black patches and are drying.",
     "black patches on coffee cherries"),
    ("coffee", "coffee_berry_disease", "COFFEE001",
     "Why are dark sunken marks appearing on my coffee fruits?",
     "dark sunken marks on coffee fruits"),
]

output = Path("data/training_examples.csv")
output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "question_text",
        "crop",
        "region",
        "symptoms",
        "problem_label",
        "source_id",
        "review_status"
    ])

    for crop, label, source, question, symptoms in examples:
        writer.writerow([
            question,
            crop,
            "",
            symptoms,
            label,
            source,
            "curated_paraphrase"
        ])

print("Dataset created successfully.")
print("Total examples:", len(examples))
print("Crop categories:", sorted(set(row[0] for row in examples)))
print("Disease categories:", len(set(row[1] for row in examples)))
print("Output:", output)
