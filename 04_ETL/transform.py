import json
from pathlib import Path
from datetime import datetime

from config import RAW_DATA_PATH
from skill_mapper import TECHNOLOGY_MAP
from skill_extractor import extract_skills
from category_mapper import classify_category
from remote_mapper import classify_remote


# ==============================
# Configuración salida
# ==============================

PROCESSED_PATH = Path("../data/processed")

PROCESSED_PATH.mkdir(
    parents=True,
    exist_ok=True
)


# ==============================
# Leer datos RAW
# ==============================

with open(
    RAW_DATA_PATH,
    "r",
    encoding="utf-8"
) as file:

    jobs = json.load(file)



# ==============================
# Tablas dimensionales
# ==============================

companies = {}
positions = {}
locations = {}
categories = {}
remote_types = {}
dates = {}
technologies = {}
skills = {}


# Tablas de hechos

fact_jobs = []

bridge_job_skill = []


# Control de duplicados Bridge

bridge_keys = set()



# ==============================
# Funciones auxiliares
# ==============================


def get_or_create_company(job):

    company_name = (
        job.get("company")
        or "Unknown"
    )


    if company_name not in companies:

        companies[company_name] = {

            "CompanyName":
                company_name,

            "CompanyLogoURL":
                job.get("company_logo") or ""

        }


    return company_name




def get_or_create_position(job):

    position_name = (
        job.get("position")
        or "Unknown"
    )


    if position_name not in positions:

        positions[position_name] = {

            "PositionName":
                position_name

        }


    return position_name




def get_or_create_location(job):

    location = (
        job.get("location")
        or "Unknown"
    ).strip()

    parts = [
        part.strip()
        for part in location.split(",")
        if part.strip()
    ]

    if location == "Unknown":
        city = "Unknown"
        country = "Unknown"

    elif len(parts) >= 2:
        city = parts[0]
        country = parts[-1]

    else:
        city = parts[0]
        country = "Unknown"

    location_key = city

    if location_key not in locations:

        locations[location_key] = {
            "Country": country,
            "City": city
        }

    return location_key



def get_or_create_category(category_name):

    category_name = (
        category_name
        or "Unknown"
    )


    if category_name not in categories:

        categories[category_name] = {

            "CategoryName":
                category_name

        }


    return category_name




def get_or_create_remote_type(remote_name):

    remote_name = (
        remote_name
        or "Unknown"
    )


    if remote_name not in remote_types:

        remote_types[remote_name] = {

            "RemoteType":
                remote_name

        }


    return remote_name




def get_or_create_technology(skill):

    technology_category = TECHNOLOGY_MAP.get(

        skill,

        "Other"

    )


    if technology_category not in technologies:

        technologies[technology_category] = {

            "TechnologyCategory":
                technology_category

        }


    return technology_category




def get_or_create_skill(skill):

    # Normalización

    skill = (
        skill
        .strip()
        .lower()
    )


    if skill not in skills:

        technology_category = (
            get_or_create_technology(skill)
        )


        skills[skill] = {

            "SkillName":
                skill,

            "TechnologyCategoryName":
                technology_category

        }


    return skill




def get_or_create_date(date_value):

    if not date_value:

        return None


    try:

        date = datetime.fromisoformat(

            date_value.replace(
                "Z",
                ""
            )

        )


    except ValueError:

        return None



    date_id = int(

        date.strftime(
            "%Y%m%d"
        )

    )


    if date_id not in dates:

        dates[date_id] = {

            "DateID":
                date_id,

            "Date":
                date.strftime(
                    "%Y-%m-%d"
                ),

            "Year":
                date.year,

            "MonthNumber":
                date.month,

            "MonthName":
                date.strftime(
                    "%B"
                ),

            "Week":
                date.isocalendar().week,

            "Quarter":
                f"Q{((date.month - 1)//3)+1}"

        }


    return date_id

# ==============================
# Transformación principal
# ==============================


for job in jobs:


    job_id = job.get("id")


    # --------------------------
    # Dimensiones básicas
    # --------------------------


    company_name = get_or_create_company(job)

    position_name = get_or_create_position(job)

    location_name = get_or_create_location(job)



    # --------------------------
    # Texto enriquecido
    # --------------------------
    #
    # Utilizamos:
    # - título del puesto
    # - descripción
    # - tags
    #
    # para detectar:
    # - categorías
    # - modalidad
    # - skills
    #


    text_content = (

        str(job.get("position") or "")

        + " "

        + str(job.get("description") or "")

        + " "

        + " ".join(
            job.get("tags", [])
        )

    )



    # --------------------------
    # Enriquecimiento categoría
    # --------------------------


    category_name = classify_category(

        text_content

    )


    category_name = get_or_create_category(

        category_name

    )



    # --------------------------
    # Enriquecimiento modalidad
    # --------------------------


    remote_type = classify_remote(

        text_content

    )


    remote_type = get_or_create_remote_type(

        remote_type

    )



    # --------------------------
    # Dimensión fecha
    # --------------------------


    date_id = get_or_create_date(

        job.get("date")

    )



    # ==========================
    # FactJobs
    # ==========================


    fact_jobs.append({


        "JobID":

            job_id,


        "CompanyName":

            company_name,


        "PositionName":

            position_name,


        "LocationName":

            location_name,


        "CategoryName":

            category_name,


        "RemoteType":

            remote_type,


        "DateID":

            date_id,


        "SalaryMin":

            job.get("salary_min") or 0,


        "SalaryMax":

            job.get("salary_max") or 0,


        "Description":

            job.get("description") or "",


        "Source":

            "RemoteOK"


    })



    # ==========================
    # BridgeJobSkill
    # ==========================


    detected_skills = extract_skills(

        text_content

    )


    for skill in detected_skills:


        skill_name = get_or_create_skill(

            skill

        )


        # Crear llave única

        bridge_key = (

            job_id,

            skill_name

        )



        # Evitar duplicados

        if bridge_key not in bridge_keys:


            bridge_keys.add(

                bridge_key

            )


            bridge_job_skill.append({


                "JobID":

                    job_id,


                "SkillName":

                    skill_name


            })
# ==============================
# Convertir diccionarios a listas
# ==============================


tables = {


    "dim_company.json":
        list(companies.values()),


    "dim_position.json":
        list(positions.values()),


    "dim_location.json":
        list(locations.values()),


    "dim_category.json":
        list(categories.values()),


    "dim_remote_type.json":
        list(remote_types.values()),


    "dim_date.json":
        list(dates.values()),


    "dim_technology.json":
        list(technologies.values()),


    "dim_skill.json":
        list(skills.values()),


    "fact_jobs.json":
        fact_jobs,


    "bridge_job_skill.json":
        bridge_job_skill

}



# ==============================
# Guardar archivos procesados
# ==============================


for filename, data in tables.items():

    output_file = PROCESSED_PATH / filename


    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:


        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


    print(
        f"Archivo generado: {output_file}"
    )



# ==============================
# Resumen ejecución
# ==============================


print("\n===== TRANSFORMACIÓN COMPLETADA =====")


print(
    f"Empresas únicas: {len(companies)}"
)


print(
    f"Posiciones únicas: {len(positions)}"
)


print(
    f"Ubicaciones únicas: {len(locations)}"
)


print(
    f"Categorías generadas: {len(categories)}"
)


print(
    f"Tipos remotos generados: {len(remote_types)}"
)


print(
    f"Tecnologías detectadas: {len(technologies)}"
)


print(
    f"Skills detectadas: {len(skills)}"
)


print(
    f"Relaciones Job-Skill: {len(bridge_job_skill)}"
)


print(
    f"Jobs procesados: {len(fact_jobs)}"
)
