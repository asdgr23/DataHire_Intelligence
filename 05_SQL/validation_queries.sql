-- ==========================================
-- VALIDACIÓN COMPLETA BASE DE DATOS DATAHIRE
-- ==========================================

-- Dimensiones

SELECT * FROM DimDate;

SELECT * FROM DimTechnology;

SELECT * FROM DimCompany;

SELECT * FROM DimPosition;

SELECT * FROM DimLocation;

SELECT * FROM DimCategory;

SELECT * FROM DimRemoteType;

SELECT * FROM DimSkill;


-- Tabla de hechos

SELECT * FROM FactJobs;


-- Tabla puente

SELECT * FROM BridgeJobSkill;


-- ==========================================
-- VALIDACIÓN DEL MODELO RELACIONAL
-- ==========================================

-- Cantidad de registros por tabla

SELECT 'DimDate' AS Tabla, COUNT(*) AS Registros FROM DimDate
UNION ALL
SELECT 'DimTechnology', COUNT(*) FROM DimTechnology
UNION ALL
SELECT 'DimCompany', COUNT(*) FROM DimCompany
UNION ALL
SELECT 'DimPosition', COUNT(*) FROM DimPosition
UNION ALL
SELECT 'DimLocation', COUNT(*) FROM DimLocation
UNION ALL
SELECT 'DimCategory', COUNT(*) FROM DimCategory
UNION ALL
SELECT 'DimRemoteType', COUNT(*) FROM DimRemoteType
UNION ALL
SELECT 'DimSkill', COUNT(*) FROM DimSkill
UNION ALL
SELECT 'FactJobs', COUNT(*) FROM FactJobs
UNION ALL
SELECT 'BridgeJobSkill', COUNT(*) FROM BridgeJobSkill;