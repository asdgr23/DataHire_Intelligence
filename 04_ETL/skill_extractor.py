TECH_SKILLS = {

    "python": "Programming",
    "java": "Programming",
    "javascript": "Programming",
    "typescript": "Programming",
    "c#": "Programming",

    "sql": "Database",
    "mysql": "Database",
    "postgresql": "Database",
    "mongodb": "Database",

    "docker": "DevOps",
    "kubernetes": "DevOps",
    "terraform": "DevOps",
    "aws": "Cloud",
    "azure": "Cloud",
    "gcp": "Cloud",

    "power bi": "Business Intelligence",
    "tableau": "Business Intelligence",

    "machine learning": "AI",
    "artificial intelligence": "AI",
    "deep learning": "AI",
    "tensorflow": "AI",

    "excel": "Analytics",
    "analytics": "Analytics",

    "marketing": "Business",
    "sales": "Business",
    "finance": "Business"

}


def extract_skills(text):

    if not text:
        return []


    text = text.lower()


    found = []


    for skill in TECH_SKILLS:

        if skill in text:

            found.append(skill)


    return found