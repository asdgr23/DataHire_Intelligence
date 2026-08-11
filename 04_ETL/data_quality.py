import json
from pathlib import Path

from config import RAW_DATA_PATH

with open(RAW_DATA_PATH, "r", encoding="utf-8") as file:
    jobs = json.load(file)

print(f"Total de ofertas: {len(jobs)}")

salary_zero = sum(
    1 for job in jobs
    if job.get("salary_min", 0) == 0
    and job.get("salary_max", 0) == 0
)

print(f"Ofertas sin salario: {salary_zero}")

location_empty = sum(
    1 for job in jobs
    if not job.get("location")
)

print(f"Ubicación vacía: {location_empty}")

companies = {
    job.get("company")
    for job in jobs
    if job.get("company")
}

print(f"Empresas únicas: {len(companies)}")

skills = []

for job in jobs:

    for tag in job.get("tags", []):

        skills.append({
            "SkillName": tag
        })

print(f"Habilidades únicas: {len(skills)}")