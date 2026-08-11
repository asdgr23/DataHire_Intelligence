import json
from pathlib import Path
import pyodbc

from config import CONNECTION_STRING

# ==============================
# Configuración
# ==============================

PROCESSED_PATH = Path("../data/processed")

# ==============================
# Leer JSON
# ==============================

def load_json(filename):

    with open(
        PROCESSED_PATH / filename,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)



# ==============================
# Insert genérico
# ==============================

def insert_rows(cursor, table, rows):

    if not rows:
        return


    columns = list(rows[0].keys())


    columns_sql = ",".join(columns)

    values_sql = ",".join(
        ["?"] * len(columns)
    )


    sql = f"""
    INSERT INTO {table}
    ({columns_sql})
    VALUES ({values_sql})
    """


    for row in rows:

        cursor.execute(
            sql,
            list(row.values())
        )



# ==============================
# Obtener IDs
# ==============================

def get_map(cursor, table, key, value):

    cursor.execute(
        f"""
        SELECT {key}, {value}
        FROM {table}
        """
    )

    result = {}

    for row in cursor.fetchall():

        map_key = row[1]

        if table == "DimLocation" and map_key:
            map_key = map_key.strip().rstrip(",").strip()

        result[map_key] = row[0]

    return result



# ==============================
# PROCESO LOAD
# ==============================


try:

    print("Conectando a SQL Server...")


    connection = pyodbc.connect(
        CONNECTION_STRING
    )


    cursor = connection.cursor()


    print(" Conexión establecida\n")


    print("Cargando dimensiones...\n")


    # --------------------------
    # DimDate
    # --------------------------

    insert_rows(
        cursor,
        "DimDate",
        load_json("dim_date.json")
    )

    print(" DimDate")


    # --------------------------
    # DimTechnology
    # --------------------------

    insert_rows(
        cursor,
        "DimTechnology",
        load_json("dim_technology.json")
    )

    print(" DimTechnology")


    # --------------------------
    # DimCompany
    # --------------------------

    insert_rows(
        cursor,
        "DimCompany",
        load_json("dim_company.json")
    )

    print(" DimCompany")


    # --------------------------
    # DimPosition
    # --------------------------

    insert_rows(
        cursor,
        "DimPosition",
        load_json("dim_position.json")
    )

    print(" DimPosition")


    # --------------------------
    # DimLocation
    # --------------------------

    insert_rows(
        cursor,
        "DimLocation",
        load_json("dim_location.json")
    )

    print(" DimLocation")


    # --------------------------
    # DimCategory
    # --------------------------

    insert_rows(
        cursor,
        "DimCategory",
        load_json("dim_category.json")
    )

    print(" DimCategory")


    # --------------------------
    # DimRemoteType
    # --------------------------

    insert_rows(
        cursor,
        "DimRemoteType",
        load_json("dim_remote_type.json")
    )

    print(" DimRemoteType")



    # ==========================
    # Crear mapas
    # ==========================


    company_map = get_map(
        cursor,
        "DimCompany",
        "CompanyID",
        "CompanyName"
    )


    position_map = get_map(
        cursor,
        "DimPosition",
        "PositionID",
        "PositionName"
    )


    location_map = get_map(
        cursor,
        "DimLocation",
        "LocationID",
        "City"
    )


    category_map = get_map(
        cursor,
        "DimCategory",
        "CategoryID",
        "CategoryName"
    )


    remote_map = get_map(
        cursor,
        "DimRemoteType",
        "RemoteTypeID",
        "RemoteType"
    )


    technology_map = get_map(
        cursor,
        "DimTechnology",
        "TechnologyID",
        "TechnologyCategory"
    )

    print("\nDEBUG technology_map:")
    print(technology_map)
    print("\n Mapas creados")



    # ==========================
    # DimSkill
    # ==========================def get_map


    skills = load_json(
        "dim_skill.json"
    )
    print("\nDEBUG primer skill:")
    print(skills[0])

    skills_to_insert = []


    for skill in skills:

        skills_to_insert.append({

    "SkillName":
        skill["SkillName"],

    "TechnologyID":
        technology_map[
            skill["TechnologyCategoryName"]
        ]

})


    insert_rows(
        cursor,
        "DimSkill",
        skills_to_insert
    )


    print(" DimSkill")



    skill_map = get_map(
        cursor,
        "DimSkill",
        "SkillID",
        "SkillName"
    )



    # ==========================
    # FactJobs
    # ==========================


    jobs = load_json(
        "fact_jobs.json"
    )


    facts = []


    for job in jobs:

        facts.append({

            "JobID":
                job["JobID"],

            "CompanyID":
                company_map[job["CompanyName"]],

            "PositionID":
                position_map[job["PositionName"]],

            "DateID":
                job["DateID"],

            "LocationID":
                location_map[
                    job["LocationName"].strip().rstrip(",").strip()
                ],

            "CategoryID":
                category_map[job["CategoryName"]],

            "RemoteTypeID":
                remote_map[job["RemoteType"]],

            "SalaryMin":
                job["SalaryMin"],

            "SalaryMax":
                job["SalaryMax"],

            "Description":
                job["Description"],

            "Source":
                job["Source"]

        })


    insert_rows(
        cursor,
        "FactJobs",
        facts
    )


    print(" FactJobs")



    # ==========================
    # Bridge
    # ==========================


    bridge = load_json(
        "bridge_job_skill.json"
    )


    bridge_rows = []


    for row in bridge:

        bridge_rows.append({

            "JobID":
                row["JobID"],

            "SkillID":
                skill_map[
                    row["SkillName"]
                ]

        })


    insert_rows(
        cursor,
        "BridgeJobSkill",
        bridge_rows
    )


    print(" BridgeJobSkill")



    connection.commit()


    print(
        "\n LOAD COMPLETADO EXITOSAMENTE"
    )


except Exception as error:

    connection.rollback()

    print(
        "\n ERROR DURANTE LOAD:"
    )

    print(error)


finally:

    if 'connection' in locals():

        connection.close()