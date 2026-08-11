# Development Log - DataHire Intelligence

---

# Day 1 - Database and Infrastructure Design

## Objectives Achieved

* Installed SQL Server Express and SQL Server Management Studio (SSMS).
* Configured `sqlcmd` and resolved server connection issues.
* Created the **DataHire** database.
* Implemented the dimensional model using a star schema.
* Created the following tables:

  * FactJobs
  * DimCompany
  * DimPosition
  * DimDate
  * DimLocation
  * DimCategory
  * DimRemoteType
  * DimTechnology
  * DimSkill
  * BridgeJobSkill
* Defined primary and foreign keys.
* Generated the database schema diagram.

## Issues Encountered

* SSMS could not detect the local SQL Server instance.
* `sqlcmd` was not installed or configured.
* The SQL Server database engine was not installed.

## Solutions Applied

* Installed SQL Server Express.
* Configured the PATH environment variable for `sqlcmd`.
* Configured the local SQL Server instance.
* Validated the connection through SQL Server Management Studio.

## Lessons Learned

* Differences between SQL Server Express, SSMS, and `sqlcmd`.
* The importance of designing the data model before implementing the ETL process.

---

# Day 2 - Extract Stage Development

## Objectives Achieved

* Developed `extract.py`.
* Consumed the public Remote OK API using `requests`.
* Implemented `config.py` to centralize project configuration.
* Used `pathlib` to build operating-system-independent file paths.
* Automatically removed the metadata object returned by the API.
* Implemented automatic creation of the `data/raw` directory.
* Stored the original JSON response without modifications.

## Issues Encountered

* `FileNotFoundError` when attempting to save the JSON file.

## Solutions Applied

* Restructured the project directory.
* Created the following data directories:

```text
data/
    raw/
    processed/
    curated/
```

* Implemented automatic directory creation using:

```python
Path(...).mkdir(parents=True, exist_ok=True)
```

## Result

* Successfully retrieved 100 job postings.
* Successfully stored the `remoteok_jobs.json` file.

## Lessons Learned

* The Extract stage should not modify source data.
* The importance of preserving a RAW copy of the original data source.

---

# Day 3 - Data Quality Assessment

## Objectives Achieved

Developed `data_quality.py` to assess data quality before starting the transformation stage.

## Results

* Total job postings:

```text
100
```

* Unique companies:

```text
87
```

* Unique skills:

```text
102
```

* Empty locations:

```text
9
```

* Job postings with salary information:

```text
0%
```

## Findings

The analysis showed that Remote OK provides very limited salary information for the collected job postings.

## Decisions Made

Keep the architecture prepared for future integration with additional job APIs, such as:

* Adzuna
* Jobicy

This would allow the project to complement the dataset with salary information from additional sources.

## Lessons Learned

Data quality should be assessed before building transformation processes. Early validation helps identify limitations in the source data and informs subsequent architectural and analytical decisions.


# Day 4 - Beginning of the Transform Stage

## Objectives Achieved

* Started the development of `transform.py`.
* Read the JSON file stored in `data/raw`.
* Inspected the JSON structure.
* Identified the fields that would populate each dimension.

## Identified Dimensions

* Company
* Position
* Date
* Location
* Skills
* Remote Type

## Decisions Made

The data would not be transformed directly into SQL Server.

Instead, temporary in-memory structures would first be built and later loaded into the database through `load.py`.

## Lessons Learned

The transformation process should remain decoupled from the storage layer.

---

# Day 5 - Data Enrichment

## Objectives Achieved

Created `skill_mapper.py`.

## Implementation

Built the following dictionary:

```python
TECHNOLOGY_MAP
```

to automatically classify skills into technology categories.

Examples:

* Python → Programming
* SQL → Database
* Docker → DevOps
* Power BI → Business Intelligence

## Integration

Implemented the following function:

```python
classify_skill()
```

to automatically enrich each skill identified in the JSON dataset.

## Decisions Made

Kept the technology mapping dictionary in a separate file to make it easier to maintain and extend.

## Lessons Learned

The Transform stage does not only clean data; it can also add business knowledge through data enrichment processes.

---

# Day 6 - Transform Process Refactoring

## Objectives Achieved

* Started processing the 100 job postings.
* Defined temporary structures representing the tables in the dimensional model.

```python
companies = {}
positions = {}
locations = {}
categories = {}
remote_types = {}
technologies = {}
skills = {}

jobs_fact = []

bridge_job_skill = []
```

## Design Decisions

Used dictionaries to build dimension records and prevent duplicate entries before assigning identifiers.

Used lists for:

* FactJobs
* BridgeJobSkill

## Next Steps

* Implement the following functions:

  * `process_company()`
  * `process_position()`
  * `process_location()`
  * `process_remote_type()`
  * `process_skills()`
  * `process_fact_job()`
* Process all 100 job postings.
* Fully populate the in-memory structures.
* Implement `load.py`.


# Day 7 - Completion of the Transform Stage

## Objectives Achieved

* Completed the development of `transform.py`.
* Integrated `skill_extractor.py` to detect skills from the title, description, and tags of each job posting.
* Integrated `category_mapper.py` to automatically classify job postings according to their professional area.
* Integrated `remote_mapper.py` to identify the employment modality (Remote, Hybrid, or On-site).
* Eliminated duplicate relationships during the generation of `BridgeJobSkill`.
* Automatically generated all processed JSON files in the `data/processed` directory.

## Results

The following processed files were successfully generated:

* `dim_company.json`
* `dim_position.json`
* `dim_location.json`
* `dim_category.json`
* `dim_remote_type.json`
* `dim_date.json`
* `dim_technology.json`
* `dim_skill.json`
* `fact_jobs.json`
* `bridge_job_skill.json`

### Processing Statistics

* Unique companies: **93**
* Unique positions: **100**
* Unique locations: **85**
* Categories: **5**
* Employment modalities: **3**
* Technologies: **8**
* Identified skills: **20**
* Job-Skill relationships: **181**
* Processed job postings: **100**

## Issues Encountered

* Job categories and employment modalities were initially classified as **Unknown**.
* Duplicate records were generated in the `BridgeJobSkill` table.
* Extracting skills exclusively from Remote OK tags significantly limited skill detection.

## Solutions Applied

* Developed automatic classifiers for job categories and employment modalities.
* Implemented a text-based skill extractor using the title, description, and tags of each job posting.
* Added a mechanism to prevent duplicate relationships between job postings and skills during transformation.

## Design Decisions

* Separated classification logic into independent modules (`skill_extractor.py`, `category_mapper.py`, and `remote_mapper.py`) to improve maintainability and code reuse.
* Centralized data enrichment logic within the **Transform** stage while keeping the Extract and Load stages decoupled.

## Lessons Learned

* The **Transform** stage does more than clean data; it can enrich datasets through business rules that significantly increase their analytical value.
* Modularizing classification logic makes the pipeline more maintainable and scalable.

## Next Objective

* Implement the **Load** stage to automatically populate the SQL Server Data Warehouse.
* Validate the dimensional model before starting dashboard development in Power BI.

---

# Day 8 - Load Stage Implementation and Data Warehouse Auditing

## Objectives Achieved

* Completed the development of `load.py`.
* Automatically loaded all dimensions into SQL Server.
* Resolved the loading of `DimSkill` by automatically assigning foreign keys to `DimTechnology`.
* Loaded the `FactJobs` fact table.
* Fully loaded the `BridgeJobSkill` bridge table.
* Executed audit queries to validate Data Warehouse consistency.

## Results

### Loaded Records

* FactJobs: **100**
* DimCompany: **93**
* DimPosition: **100**
* DimDate: **4**
* DimLocation: **85**
* DimCategory: **5**
* DimRemoteType: **3**
* DimTechnology: **8**
* DimSkill: **20**
* BridgeJobSkill: **181**

### Validation Results

Audit queries confirmed:

* No duplicate records in the dimensions.
* Referential integrity across the dimensional model.
* No orphan foreign keys.
* Correct association of job postings with companies, positions, dates, locations, categories, and employment modalities.
* Correct operation of the automatic technology, skill, and category classification processes.

## Issues Encountered

* Error while loading `DimSkill` due to inconsistencies between the attribute name generated during transformation and the attribute expected during loading.
* Primary key violations caused by duplicate relationships in `BridgeJobSkill`.

## Solutions Applied

* Adjusted the loading process to correctly use the `TechnologyCategoryName` attribute.
* Verified lookup maps before loading dependent dimensions.
* Removed duplicate relationships during the Transform stage.
* Performed a complete database reload to validate the end-to-end ETL pipeline.

## Design Decisions

* Resolved surrogate keys (`IDENTITY`) during the Load stage using lookup maps retrieved from SQL Server.
* Kept the loading process independent from transformation to facilitate future incremental loads.

## Lessons Learned

* The Load stage does not end when records are inserted; data quality, consistency, and Data Warehouse integrity must also be validated.
* A reliable ETL process requires post-load auditing to ensure that the resulting data can be safely consumed by analytical models and dashboards.

## Next Objective

* Connect SQL Server to Power BI.
* Build the semantic model.
* Develop the **DataHire Intelligence** executive dashboard with indicators focused on labor market analysis.

---

# Day 9 - Power BI Integration and Analytical Dashboard Development

## Objectives Achieved

* Connected the DataHire Intelligence Data Warehouse to Power BI.
* Built and validated the semantic model using the dimensional schema stored in SQL Server.
* Developed visualizations focused on labor market demand analysis.
* Created indicators to analyze categories, skills, technologies, companies, employment modalities, and locations.
* Identified and corrected inconsistencies in the location dimension.
* Validated data loaded into SQL Server before using it in the dashboard.
* Implemented KPI indicators for the executive dashboard.

## Results

### Final Data Warehouse Validation

After performing a complete reload of the ETL pipeline, data consistency was verified through audit queries.

The final results were:

* FactJobs: **100**
* Unique jobs: **100**
* DimLocation: **87**
* DimSkill: **15**
* BridgeJobSkill: **64**

The validation confirmed that all 100 processed job postings were correctly stored and that there were no duplicate JobIDs.

## Visualizations Developed

Visualizations were created to analyze different dimensions of the labor market:

* Job demand by category.
* Most in-demand skills.
* Most in-demand technologies.
* Job postings by company.
* Recruitment insights.
* Distribution by employment modality.
* Geographic distribution of job postings.
* Top 10 locations by number of job postings.

In the geographic analysis, Anupgarh had the highest number of job postings in the sample, with **4 postings**.

## Employment Modality Analysis

The current distribution of job postings by employment modality was:

* Unknown: **96**
* Remote: **3**
* Hybrid: **1**

Therefore, only 4 job postings were explicitly identified as Remote or Hybrid.

Because 96% of the job postings do not specify an employment modality, this indicator should be interpreted cautiously and should not be considered a definitive representation of the remote-work market.

## KPI Indicators

The following indicators were defined to provide an overview of the dataset:

* Total Vacancies: **100**
* Companies: **87**
* Skills Identified: **15**
* Remote / Hybrid Vacancies: **4**

## Issues Encountered

* The `DimLocation` dimension contained inconsistencies between the location stored in `FactJobs` and the value used as the lookup key in `DimLocation`.
* Some locations from Remote OK contained only a city followed by a comma, while others contained multiple geographic components.
* A `FactJobs` loading error occurred due to differences between values such as `"Thunder Bay,"` and `"Thunder Bay"`.
* The same issue was later identified with composite locations such as `"New York, New York, New York, United States"`.
* The employment modality field contained a high proportion of `Unknown` values, limiting the interpretation of the remote-work analysis.

## Solutions Applied

* Modified `get_or_create_location()` during the Transform stage to normalize location values.
* Established a city-based lookup key to maintain consistency between `DimLocation` and `FactJobs`.
* Removed unnecessary spaces and commas from location values through normalization.
* Modified `load.py` to use City as the lookup attribute for `DimLocation`.
* Adjusted the generation of `location_map` to use normalized values.
* Added `rollback()` to the error-handling logic in `load.py`, preventing partial loads in SQL Server when an exception occurs.
* Performed a complete Data Warehouse reload after applying the corrections.
* Verified that `load.py` completed successfully and that the main tables contained the expected number of records.
* In Power BI, excluded `Unknown` values from geographic analyses to prevent unknown values from dominating the visualizations.

## Design Decisions

* Keep location normalization within the Transform stage rather than performing manual corrections in Power BI.
* Use City as the lookup key for associating job postings with `DimLocation`.
* Preserve `Unknown` values when the source does not provide sufficient information, rather than inventing or inferring geographic data.
* Use Top N filters to focus geographic analysis on locations with the highest number of job postings.
* Present the high number of `Unknown` employment modalities as a data-quality limitation rather than interpreting those records as a specific employment type.
* Use DAX measures to generate KPI indicators dynamically from the semantic model.
* Maintain separation between the Data Warehouse and visualization layer, using Power BI as the analytical layer over SQL Server data.

## Lessons Learned

* Integrating a visualization tool can reveal data-quality issues that may not be obvious during earlier ETL stages.
* Consistency between dimension keys and fact-table keys is essential for relationships to work correctly.
* Unknown values should not automatically be removed; when they represent a genuine limitation of the source, they should be preserved and properly documented.
* Visualizations should be based on dynamic measures rather than static values to support future dataset updates.
* An analytical dashboard must consider data limitations before turning results into business conclusions.
* The visualization stage can also act as an ETL validation mechanism by revealing inconsistencies in relationships, dimensions, and categorical values.

## Next Objectives

* Finalize the visual design of the DataHire Intelligence executive dashboard.
* Review and validate all Power BI indicators and visualizations.
* Document the main findings from the labor market analysis.
* Prepare the project for migration and integration with Databricks.
* Organize and publish the project source code and documentation on GitHub.

---

# Day 10 - Medallion Architecture and Gold Analytical Layer in Databricks

## Objectives Achieved

* Integrated the processed DataHire Intelligence data into Databricks.
* Implemented the Medallion Architecture using **Bronze, Silver, and Gold** layers.
* Loaded processed JSON files from `data/processed`.
* Validated data structure and data types in Bronze.
* Implemented data cleaning, normalization, and validation processes in Silver.
* Built analytical datasets focused on business questions in Gold.
* Persisted Gold datasets as Delta tables.
* Validated results and record counts across the different layers.

## Bronze Layer

Processed JSON files generated during the transformation stage were loaded into the Bronze layer.

The `multiline` option was required when reading the JSON files due to their document structure.

The Bronze layer preserves the input data from the previous stage without applying significant analytical transformations.

## Silver Layer

The data was prepared for analytical consumption through:

* Data type conversion.
* Field normalization.
* Value cleaning.
* Identifier validation.
* Duplicate detection.
* Null-value validation.
* Validation of job-skill relationships.
* Category and technology validation.

### Data Quality Results

* Silver records: **100**
* Duplicate JobIDs: **0**
* Null records: **0**
* Job postings without salary: **99**
* Job postings with salary: **1**
* Companies loaded: **87**
* Duplicate companies: **0**
* Companies with empty or null names: **0**
* Locations loaded: **87**
* Unknown cities: **2**
* Unknown countries: **87**
* Categories loaded: **3**
* Duplicate categories: **0**
* Null or empty categories: **0**
* Employment modalities: **3**
* Skills loaded: **15**
* Duplicate skills: **0**
* Skills without a technology category: **0**
* Skills with an invalid technology category: **0**
* Job-Skill relationships: **64**
* Duplicate Job-Skill relationships: **0**
* Relationships with non-existent JobIDs: **0**
* Relationships with non-existent Skills: **0**

## Gold Layer

Business-oriented datasets were created for analytical consumption and KPI generation.

### Generated Datasets

* `gold_job_overview`
* `gold_skills_demand`
* `gold_technology_demand`
* `gold_category_demand`
* `gold_remote_demand`
* `gold_location_demand`
* `gold_salary_analysis`
* `gold_kpi_summary`

### Key Results

#### Most In-Demand Skills

* `finance`: **21**
* `marketing`: **14**
* `excel`: **7**
* `sales`: **6**
* `typescript`: **4**

The technology category with the highest demand was:

* `Finance`: **21**

#### Demand by Category

* `Other`: **81**
* `Software Development`: **15**
* `Marketing`: **4**

Total job postings analyzed: **100**

#### Employment Modality

* `Unknown`: **96**
* `Remote`: **3**
* `Hybrid`: **1**

Total job postings analyzed: **100**

#### Locations with the Most Job Postings

* `Anupgarh`: **4**
* `Indiana`: **3**
* `Miles`: **2**
* `Loch Sport`: **2**
* `Foresight`: **2**
* `Puzzle Pocket`: **2**
* `Marwar Junction`: **2**
* `Queensland`: **2**
* `Full Sutton`: **2**
* `New York`: **2**

Because the source contains locations with different geographic levels of detail, the field was treated as `Location` rather than exclusively as a city.

#### Salary Analysis

Only **1 out of 100 job postings** contained salary information.

* Minimum salary recorded: **50,000**
* Maximum salary recorded: **210,000**

Due to the limited availability of salary information, these values should not be considered representative of the overall labor market.

## Executive KPI Summary

A `gold_kpi_summary` dataset was created to consolidate the project's main indicators.

| KPI                         |  Result |
| --------------------------- | ------: |
| Total job postings          | **100** |
| Companies                   |  **87** |
| Positions                   | **100** |
| Locations                   |  **87** |
| Job postings with salary    |   **1** |
| Job postings without salary |  **99** |
| Remote job postings         |   **3** |
| Hybrid job postings         |   **1** |

## Data Persistence

The Gold datasets were stored as Delta tables in Databricks.

The tables were verified to be persistent and non-temporary.

### Gold Tables Created

* `gold_job_overview`
* `gold_skills_demand`
* `gold_technology_demand`
* `gold_category_demand`
* `gold_remote_demand`
* `gold_location_demand`
* `gold_salary_analysis`
* `gold_kpi_summary`

## Issues Encountered

* Initial errors when reading JSON files due to their multiline structure.
* Variable reference errors while building some Gold DataFrames.
* The need to explicitly import aggregation functions such as `min` and `max`.
* Unknown values in certain attributes originating from the source data.

## Solutions Applied

* Used `multiline=True` when reading JSON files.
* Reviewed notebook cell execution order.
* Corrected PySpark function imports.
* Systematically validated results before persisting Gold tables.
* Preserved unknown values when there was insufficient information to infer a valid value.

## Design Decisions

* Implemented a Medallion Architecture to clearly separate raw, prepared, and business-oriented data.
* Kept Bronze as the representation of the input data.
* Used Silver for data quality, cleaning, and normalization.
* Used Gold exclusively for datasets designed to answer business questions.
* Persisted Gold datasets as Delta tables to facilitate reuse by analytical tools.
* Avoided artificially imputing salary or geographic information that was not available in the source.

## Lessons Learned

* Medallion Architecture provides a clear separation of responsibilities across data-processing stages.
* Data quality must be evaluated before generating business indicators.
* Missing values should not be arbitrarily replaced when doing so could alter the interpretation of results.
* A Gold layer should answer specific business questions rather than simply replicate Silver tables.
* Delta persistence turns notebook results into reusable data assets.
* Source-data limitations should be considered when interpreting analytical indicators.

## Next Objectives

* Publish the complete project to GitHub.
* Review and improve the Power BI dashboard.
* Document the complete project architecture.
* Implement a focused Microsoft Fabric component to complement the experience gained with Databricks.
* Prepare foundational Google Cloud and BigQuery knowledge for the technical assessment.
* Prepare the technical presentation and defense of DataHire Intelligence for the interview.

