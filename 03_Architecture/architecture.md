[ APIs: Adzuna, Remote OK, Jobicy ]
                │
                ▼
  [ GCP: Cloud Functions + GCS ]  --->  Ingesta de JSON crudo (Data Lake Raw)
                │
                ▼
     [ Databricks (PySpark) ]     --->  Limpieza, NLP (extracción de tags),
                                        cálculo de co-ocurrencias e intervalos salariales
                │
                ▼
       [ GCP BigQuery / Delta ]   --->  Almacenamiento de tablas procesadas y refinadas
                │
                ▼
     [ Microsoft Fabric / PBI ]   --->  Modelo semántico, tableros finales y reporte


     Version simplificada
APIs

↓

Cloud Functions

↓

Cloud Storage (Raw)

↓

Databricks

↓

BigQuery

↓

Power BI
     

Modelo relacional (SQL)

                     DimCompany
                          │
                          │
                          ▼
                     FactJobs
      ┌──────────────┼──────────────┐
      │              │              │
      ▼              ▼              ▼
 DimPosition     DimDate      DimLocation
      │                             │
      │                             ▼
      │                     DimRemoteType
      │
      ▼
 DimCategory
      │
      ▼
BridgeJobSkill
      │
      ▼
 DimSkill
      │
      ▼
DimTechnology