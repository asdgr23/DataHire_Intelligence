USE DataHire

-- Validación del Data Warehouse

--1.Conteo general de tablas

SELECT 'FactJobs' AS Tabla, COUNT(*) AS Registros
FROM FactJobs

UNION ALL

SELECT 'DimCompany', COUNT(*)
FROM DimCompany

UNION ALL

SELECT 'DimPosition', COUNT(*)
FROM DimPosition

UNION ALL

SELECT 'DimDate', COUNT(*)
FROM DimDate

UNION ALL

SELECT 'DimLocation', COUNT(*)
FROM DimLocation

UNION ALL

SELECT 'DimCategory', COUNT(*)
FROM DimCategory

UNION ALL

SELECT 'DimRemoteType', COUNT(*)
FROM DimRemoteType

UNION ALL

SELECT 'DimTechnology', COUNT(*)
FROM DimTechnology

UNION ALL

SELECT 'DimSkill', COUNT(*)
FROM DimSkill

UNION ALL

SELECT 'BridgeJobSkill', COUNT(*)
FROM BridgeJobSkill;

--2.Validar duplicados en dimensiones
-- Empresas duplicadas
SELECT 
    CompanyName,
    COUNT(*) AS Total
FROM DimCompany
GROUP BY CompanyName
HAVING COUNT(*) > 1;

 -- Posiciones duplicadas
 SELECT 
    PositionName,
    COUNT(*) AS Total
FROM DimPosition
GROUP BY PositionName
HAVING COUNT(*) > 1;

-- Skills duplicadas
SELECT 
    SkillName,
    COUNT(*) AS Total
FROM DimSkill
GROUP BY SkillName
HAVING COUNT(*) > 1;

--3. Validar datos obligatorios
-- FactJobs sin empresa
SELECT *
FROM FactJobs
WHERE CompanyID IS NULL;

-- Ofertas sin fecha
SELECT *
FROM FactJobs
WHERE DateID IS NULL;

-- Puestos sin nombre
SELECT *
FROM DimPosition
WHERE PositionName IS NULL
OR PositionName = '';

-- Skills sin tecnología 
SELECT 
    S.SkillName
FROM DimSkill S
LEFT JOIN DimTechnology T
ON S.TechnologyID = T.TechnologyID
WHERE T.TechnologyID IS NULL;

--4.Validar relaciones entre tablar
-- Jobs sin empresa asociada
SELECT 
    F.JobID,
    F.CompanyID
FROM FactJobs F
LEFT JOIN DimCompany C
ON F.CompanyID = C.CompanyID
WHERE C.CompanyID IS NULL;

-- Skills sin tecnología
SELECT 
    S.SkillName
FROM DimSkill S
LEFT JOIN DimTechnology T
ON S.TechnologyID = T.TechnologyID
WHERE T.TechnologyID IS NULL;

--5.Validación del negocio
-- Top empresas con más ofertas
SELECT TOP 10
    C.CompanyName,
    COUNT(*) AS TotalVacantes
FROM FactJobs F
INNER JOIN DimCompany C
ON F.CompanyID = C.CompanyID
GROUP BY C.CompanyName
ORDER BY TotalVacantes DESC;

--Top tecnologías más demandadas
SELECT TOP 10
    T.TechnologyCategory,
    COUNT(*) AS Demanda
FROM BridgeJobSkill B
INNER JOIN DimSkill S
ON B.SkillID = S.SkillID
INNER JOIN DimTechnology T
ON S.TechnologyID = T.TechnologyID
GROUP BY T.TechnologyCategory
ORDER BY Demanda DESC;

-- Skills mas frecuentes
SELECT TOP 15
    S.SkillName,
    COUNT(*) AS VecesSolicitada
FROM BridgeJobSkill B
INNER JOIN DimSkill S
ON B.SkillID = S.SkillID
GROUP BY S.SkillName
ORDER BY VecesSolicitada DESC;