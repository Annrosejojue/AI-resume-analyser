import csv
from pathlib import Path
from typing import List

def load_skills(csv_path: Path) -> List[str]:
    skills = []
    with csv_path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            skills.append(row["skill"].strip())
    return skills
