
import csv

sources = [
    [
        "MAIZE001",
        "Ethiopian Maize Production Manual",
        "Ethiopian Ministry of Agriculture, EIAR and ATI",
        "2024",
        "https://www.moa.gov.et/wp-content/uploads/2024/08/%E1%89%A0%E1%8B%9D%E1%8A%93%E1%89%A5-%E1%8A%A5%E1%8A%93-%E1%89%A0%E1%88%98%E1%88%B5%E1%8A%96-%E1%8B%A8%E1%89%A0%E1%89%86%E1%88%8E-%E1%88%B0%E1%89%A5%E1%88%8D-%E1%8B%A8%E1%8A%A0%E1%88%98%E1%88%AB%E1%88%A8%E1%89%B5.pdf",
        "maize",
        "Disease names and visual symptom descriptions, section 8.3"
    ],
    [
        "WHEAT001",
        "Pest and Vector Management Plan for Ethiopia Wheat Value Chain Development Project",
        "FDRE Ministry of Agriculture",
        "2023",
        "https://www.moa.gov.et/wp-content/uploads/2024/07/pvmp-ecs-wvcdp.pdf",
        "wheat",
        "Wheat disease symptoms and integrated management"
    ],
    [
        "COFFEE001",
        "Genetic composition and diversity of Arabica coffee in Ethiopia",
        "Molecular Ecology research",
        "2022",
        "https://onlinelibrary.wiley.com/doi/10.1111/mec.16458",
        "coffee",
        "Coffee leaf rust and coffee berry disease symptoms"
    ]
]

with open("data/sources.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "source_id", "title", "organization",
        "year", "url", "crop", "notes"
    ])
    writer.writerows(sources)

print("Three agricultural sources registered.")
