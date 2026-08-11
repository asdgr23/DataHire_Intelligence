# DataHire Intelligence

## Labor Market Analytics & Data Engineering Project

DataHire Intelligence is an end-to-end data analytics project designed to analyze the remote labor market and identify patterns in job demand, skills, technologies, salary availability, job categories, remote work modalities, and geographic distribution.

The project was developed as a practical data engineering and analytics solution, integrating **Python, SQL Server, Databricks, and Power BI** into a multi-layer data pipeline.

---

## Business Problem

The labor market generates a large amount of job posting data, but this information is often unstructured and difficult to analyze.

Recruitment companies, professionals, students, and educational institutions can benefit from understanding:

* Which skills are most frequently requested.
* Which technologies are in demand.
* Which job categories have the greatest demand.
* How salary information is distributed.
* Which remote work modalities are most common.
* Which locations have the highest number of job postings.
* How the demand for technological skills is distributed across categories.

**DataHire Intelligence** transforms raw job posting data into structured analytical datasets that can support these types of decisions.

---

## Project Objectives

The main objectives of the project are to:

1. Extract job posting data from a public API.
2. Transform and standardize semi-structured JSON data.
3. Apply data quality and validation rules.
4. Build a dimensional data warehouse using SQL Server.
5. Implement a Medallion Architecture using Databricks.
6. Create analytical datasets in the Gold layer.
7. Develop a Power BI dashboard for business analysis.
8. Document the complete development process and architecture.

---

## Data Source

The project uses job posting data from the **RemoteOK API**.

The raw API response contains information such as:

* Job ID
* Company
* Position
* Tags
* Description
* Location
* Salary range
* Application URL
* Publication date
* Job URL

The raw response is stored locally as JSON and subsequently processed through the ETL pipeline.

---

## Architecture

The project follows an end-to-end data pipeline:

```text
                    RemoteOK API
                         │
                         ▼
                  ┌─────────────┐
                  │    Extract  │
                  │   Python    │
                  └──────┬──────┘
                         │
                         ▼
                  data/raw JSON
                         │
                         ▼
                  ┌─────────────┐
                  │  Transform  │
                  │   Python    │
                  └──────┬──────┘
                         │
                         ▼
               data/processed JSON
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
        SQL Server             Databricks
      Data Warehouse          Medallion Architecture
                                    │
                     ┌──────────────┼──────────────┐
                     ▼              ▼              ▼
                   Bronze         Silver           Gold
                     │              │              │
                     └──────────────┴──────────────┘
                                    │
                                    ▼
                               Power BI
                                    │
                                    ▼
                              Dashboard
```

---

## ETL Pipeline

The Python ETL pipeline is divided into three main stages.

### Extract

The extraction process retrieves job postings from the RemoteOK API and stores the raw response in:

```text
data/raw/remoteok_jobs.json
```

The API metadata element is removed before processing the job records.

### Transform

The transformation stage:

* Standardizes field names.
* Cleans job descriptions and locations.
* Extracts skills from job information.
* Maps skills to technology categories.
* Classifies job categories.
* Determines remote work type.
* Creates date identifiers.
* Generates dimension datasets.
* Creates fact and bridge datasets.

Processed datasets are stored in:

```text
data/processed/
```

The processed model includes:

* `fact_jobs.json`
* `dim_company.json`
* `dim_position.json`
* `dim_date.json`
* `dim_location.json`
* `dim_category.json`
* `dim_remote_type.json`
* `dim_skill.json`
* `dim_technology.json`
* `bridge_job_skill.json`

### Load

The loading stage populates the SQL Server Data Warehouse using the processed JSON datasets.

The process respects dimensional dependencies and uses lookup mappings to resolve surrogate keys.

Database connectivity is configured through environment variables rather than hard-coded credentials.

---

## Data Quality

Data quality checks were implemented throughout the pipeline.

The dataset currently contains:

| Metric                  | Result |
| ----------------------- | -----: |
| Job postings            |    100 |
| Companies               |     87 |
| Locations               |     87 |
| Categories              |      3 |
| Remote types            |      3 |
| Technology categories   |      7 |
| Skills                  |     15 |
| Job-Skill relationships |     64 |

Additional validations include:

* Duplicate JobID detection.
* Duplicate dimension detection.
* Null and empty value checks.
* Referential integrity validation.
* Salary availability analysis.
* Unknown location detection.
* Unknown remote type detection.
* Validation of Job-Skill relationships.

---

## SQL Server Data Warehouse

The SQL Server layer uses a dimensional model designed for analytical queries.

The main fact table is:

```text
FactJobs
```

The main dimensions include:

```text
DimCompany
DimPosition
DimDate
DimLocation
DimCategory
DimRemoteType
DimSkill
DimTechnology
```

A bridge table is used to represent the many-to-many relationship between jobs and skills:

```text
BridgeJobSkill
```

This structure allows analytical queries to efficiently explore job demand from multiple dimensions.

---

## Databricks Medallion Architecture

Databricks implements a Medallion Architecture with three layers.

### Bronze

The Bronze layer contains the ingested source data with minimal transformation.

Notebook:

```text
06_Databricks/01_DataHire_Bronze_Ingestion.ipynb
```

### Silver

The Silver layer performs data cleaning, normalization, validation, and preparation for analytical consumption.

Notebook:

```text
06_Databricks/02_DataHire_Silver_Transformatior.ipynb
```

The Silver layer includes validation of:

* Job IDs
* Companies
* Locations
* Categories
* Remote types
* Technologies
* Skills
* Job-Skill relationships
* Salary availability

### Gold

The Gold layer contains analytical datasets designed for consumption by BI tools.

Notebook:

```text
06_Databricks/03_Datahire_Gold_Aggregation.ipynb
```

The Gold layer currently includes analytical tables for:

* Job overview
* KPI summary
* Skill demand
* Technology demand
* Category demand
* Remote work demand
* Location demand
* Salary analysis

---

## Power BI

The final analytical layer is consumed through a Power BI dashboard.

Dashboard file:

```text
datahire dashboard.pbix
```

The dashboard is designed to provide an overview of the labor market and allow users to explore:

* Total job postings.
* Skill demand.
* Technology categories.
* Job categories.
* Remote work modalities.
* Geographic demand.
* Salary availability and ranges.

The dashboard connects the analytical results to a business-oriented visualization layer.

---

## Repository Structure

```text
DataHire/
│
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
│
├── 01_Business/
│   └── BusinessProblem.md
│
├── 02_DataSource/
│   └── Apis.md
│
├── 03_Architecture/
│   └── architecture.md
│
├── 04_ETL/
│   ├── category_mapper.py
│   ├── config.py
│   ├── data_quality.py
│   ├── extract.py
│   ├── load.py
│   ├── pipeline.py
│   ├── remote_mapper.py
│   ├── skill_extractor.py
│   ├── skill_mapper.py
│   ├── test_connection.py
│   └── transform.py
│
├── 05_SQL/
│   ├── create_tables.sql
│   ├── validation_datawarehouse_queries.sql
│   └── validation_queries.sql
│
├── 06_Databricks/
│   ├── 01_DataHire_Bronze_Ingestion.ipynb
│   ├── 02_DataHire_Silver_Transformatior.ipynb
│   └── 03_Datahire_Gold_Aggregation.ipynb
│
├── 10_Documentation/
│   └── DevelopmentLog.md
│
├── assets/
│   ├── DataHireIntelligence_DataModel.PNG
│   └── DataHireIntelligence_DataModel.txt
│
├── data/
│   ├── raw/
│   │   └── remoteok_jobs.json
│   │
│   └── processed/
│       ├── bridge_job_skill.json
│       ├── dim_category.json
│       ├── dim_company.json
│       ├── dim_date.json
│       ├── dim_location.json
│       ├── dim_position.json
│       ├── dim_remote_type.json
│       ├── dim_skill.json
│       ├── dim_technology.json
│       └── fact_jobs.json
│
└── datahire dashboard.pbix
```

---

## Technologies

| Technology   | Purpose                                          |
| ------------ | ------------------------------------------------ |
| Python       | ETL, data transformation and data quality        |
| PyODBC       | SQL Server connectivity                          |
| SQL Server   | Data warehouse                                   |
| SQL          | Data modeling and analytical queries             |
| Databricks   | Medallion Architecture and analytical processing |
| Apache Spark | Data transformation and aggregation              |
| Power BI     | Data visualization and dashboarding              |
| Git / GitHub | Version control and project documentation        |

---

## Configuration

Sensitive configuration values are stored in a local `.env` file and are intentionally excluded from version control.

Create a local `.env` file based on:

```text
DB_DRIVER=ODBC Driver 17 for SQL Server
DB_SERVER=your_server
DB_DATABASE=DataHire
```

The `.env.example` file is included as a template.

> Never commit the `.env` file or other credentials to the repository.

---

## Project Status

### Completed

* [x] Business problem definition
* [x] API data source definition
* [x] Project architecture
* [x] Python extraction pipeline
* [x] Data transformation
* [x] Skill extraction and classification
* [x] Data quality validation
* [x] SQL Server dimensional model
* [x] SQL Server data loading
* [x] Databricks Bronze layer
* [x] Databricks Silver layer
* [x] Databricks Gold layer
* [x] Gold analytical datasets
* [x] Power BI dashboard
* [x] Development documentation
* [x] Git repository configuration

### Future Improvements

* [ ] Integrate Microsoft Fabric.
* [ ] Integrate Google BigQuery.
* [ ] Automate the complete pipeline.
* [ ] Implement incremental data loading.
* [ ] Expand the dataset with additional job postings.
* [ ] Improve geographic normalization.
* [ ] Expand salary analysis as more salary data becomes available.
* [ ] Implement automated data quality monitoring.
* [ ] Deploy the analytics solution to a cloud environment.

---

## Key Analytical Questions

DataHire Intelligence is designed to answer questions such as:

1. Which skills are most demanded in the current dataset?
2. Which technology categories have the highest demand?
3. Which job categories contain the most opportunities?
4. How many job postings include salary information?
5. What salary ranges are available?
6. Which remote work modalities are most common?
7. Which locations have the highest number of job postings?
8. Which companies appear most frequently in the dataset?

---

## Documentation

The development process is documented chronologically in:

```text
10_Documentation/DevelopmentLog.md
```

The documentation includes the evolution of the project, technical decisions, encountered issues, solutions, and implementation progress.

---

## Author

**Angie De Gracia**

Data & Software Development Project

Panama
