CREATE DATABASE DataHire;
GO

USE DataHire;
GO

---------------------------------------------------
-- COMPANY
---------------------------------------------------

CREATE TABLE DimCompany(
    CompanyID INT IDENTITY(1,1) PRIMARY KEY,
    CompanyName NVARCHAR(200) NOT NULL,
    CompanyLogoURL NVARCHAR(500)
);

---------------------------------------------------
-- POSITION
---------------------------------------------------

CREATE TABLE DimPosition(
    PositionID INT IDENTITY(1,1) PRIMARY KEY,
    PositionName NVARCHAR(200) NOT NULL
);

---------------------------------------------------
-- DATE
---------------------------------------------------

CREATE TABLE DimDate(
    DateID INT PRIMARY KEY,
    [Date] DATE NOT NULL,
    [Year] INT NOT NULL,
    MonthNumber INT NOT NULL,
    MonthName NVARCHAR(20),
    Week INT,
    Quarter NVARCHAR(10)
);

---------------------------------------------------
-- LOCATION
---------------------------------------------------

CREATE TABLE DimLocation(
    LocationID INT IDENTITY(1,1) PRIMARY KEY,
    Country NVARCHAR(100),
    City NVARCHAR(100)
);

---------------------------------------------------
-- CATEGORY
---------------------------------------------------

CREATE TABLE DimCategory(
    CategoryID INT IDENTITY(1,1) PRIMARY KEY,
    CategoryName NVARCHAR(100)
);

---------------------------------------------------
-- REMOTE TYPE
---------------------------------------------------

CREATE TABLE DimRemoteType(
    RemoteTypeID INT IDENTITY(1,1) PRIMARY KEY,
    RemoteType NVARCHAR(50)
);

---------------------------------------------------
-- TECHNOLOGY
---------------------------------------------------

CREATE TABLE DimTechnology(
    TechnologyID INT IDENTITY(1,1) PRIMARY KEY,
    TechnologyCategory NVARCHAR(100)
);

---------------------------------------------------
-- SKILL
---------------------------------------------------

CREATE TABLE DimSkill(
    SkillID INT IDENTITY(1,1) PRIMARY KEY,
    TechnologyID INT NOT NULL,
    SkillName NVARCHAR(100) NOT NULL,

    CONSTRAINT FK_DimSkill_Technology
        FOREIGN KEY (TechnologyID)
        REFERENCES DimTechnology(TechnologyID)
);

---------------------------------------------------
-- FACT JOBS
---------------------------------------------------

CREATE TABLE FactJobs(

    JobID INT PRIMARY KEY,

    CompanyID INT NOT NULL,

    PositionID INT NOT NULL,

    DateID INT NOT NULL,

    LocationID INT NOT NULL,

    CategoryID INT NOT NULL,

    RemoteTypeID INT NOT NULL,

    SalaryMin DECIMAL(10,2),

    SalaryMax DECIMAL(10,2),

    Description NVARCHAR(MAX),

    Source NVARCHAR(100),

    CONSTRAINT FK_FactJobs_Company
        FOREIGN KEY (CompanyID)
        REFERENCES DimCompany(CompanyID),

    CONSTRAINT FK_FactJobs_Position
        FOREIGN KEY (PositionID)
        REFERENCES DimPosition(PositionID),

    CONSTRAINT FK_FactJobs_Date
        FOREIGN KEY (DateID)
        REFERENCES DimDate(DateID),

    CONSTRAINT FK_FactJobs_Location
        FOREIGN KEY (LocationID)
        REFERENCES DimLocation(LocationID),

    CONSTRAINT FK_FactJobs_Category
        FOREIGN KEY (CategoryID)
        REFERENCES DimCategory(CategoryID),

    CONSTRAINT FK_FactJobs_Remote
        FOREIGN KEY (RemoteTypeID)
        REFERENCES DimRemoteType(RemoteTypeID)

);

---------------------------------------------------
-- BRIDGE JOB SKILL
---------------------------------------------------

CREATE TABLE BridgeJobSkill(

    JobID INT NOT NULL,

    SkillID INT NOT NULL,

    PRIMARY KEY(JobID, SkillID),

    CONSTRAINT FK_JobSkill_Job
        FOREIGN KEY(JobID)
        REFERENCES FactJobs(JobID),

    CONSTRAINT FK_JobSkill_Skill
        FOREIGN KEY(SkillID)
        REFERENCES DimSkill(SkillID)

);