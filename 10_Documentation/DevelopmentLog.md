# Development Log - DataHire Intelligence

---

# Día 1 - Diseño de la base de datos e infraestructura

## Objetivos alcanzados

- Instalación de SQL Server Express y SQL Server Management Studio.
- Configuración de `sqlcmd` y resolución de problemas de conexión al servidor.
- Creación de la base de datos **DataHire**.
- Implementación del modelo dimensional (esquema estrella).
- Creación de las tablas:
  - FactJobs
  - DimCompany
  - DimPosition
  - DimDate
  - DimLocation
  - DimCategory
  - DimRemoteType
  - DimTechnology
  - DimSkill
  - BridgeJobSkill
- Definición de llaves primarias y foráneas.
- Generación del diagrama de la base de datos.

## Problemas encontrados

- SSMS no detectaba la instancia local.
- `sqlcmd` no estaba instalado ni configurado.
- El motor de SQL Server no estaba instalado.

## Soluciones aplicadas

- Instalación de SQL Server Express.
- Configuración del PATH para `sqlcmd`.
- Configuración de la instancia local.
- Validación de la conexión desde SQL Server Management Studio.

## Lecciones aprendidas

- Diferencias entre SQL Server Express, SSMS y sqlcmd.
- Importancia de diseñar primero el modelo de datos antes del ETL.

---

# Día 2 - Desarrollo de la etapa Extract

## Objetivos alcanzados

- Desarrollo de `extract.py`.
- Consumo de la API pública de Remote OK utilizando `requests`.
- Implementación del archivo `config.py` para centralizar la configuración.
- Uso de `pathlib` para construir rutas independientes del sistema operativo.
- Eliminación automática del objeto de metadatos que devuelve la API.
- Creación automática de la carpeta `data/raw`.
- Almacenamiento del JSON original sin modificar.

## Problemas encontrados

- Error `FileNotFoundError` al intentar guardar el JSON.

## Soluciones aplicadas

- Reestructuración del proyecto.
- Creación de la carpeta:

```
data/
    raw/
    processed/
    curated/
```

- Creación automática de directorios mediante:

```python
Path(...).mkdir(parents=True, exist_ok=True)
```

## Resultado

- Descarga exitosa de 100 ofertas laborales.
- Almacenamiento correcto del archivo `remoteok_jobs.json`.

## Lecciones aprendidas

- Una etapa Extract nunca modifica los datos.
- La importancia de conservar una copia RAW del origen.

---

# Día 3 - Data Quality Assessment

## Objetivos alcanzados

Desarrollo de `data_quality.py` para inspeccionar la calidad de los datos antes de iniciar la transformación.

## Resultados obtenidos

- Total de ofertas:

```
100
```

- Empresas únicas:

```
87
```

- Skills únicas:

```
102
```

- Ubicaciones vacías:

```
9
```

- Salarios disponibles:

```
0%
```

## Hallazgos

Se detectó que Remote OK prácticamente no publica salarios.

## Decisiones tomadas

Mantener la arquitectura preparada para integrar posteriormente:

- Adzuna
- Jobicy

con el objetivo de complementar la información salarial.

## Lecciones aprendidas

La calidad de los datos debe evaluarse antes de construir cualquier proceso de transformación.

---

# Día 4 - Inicio de la etapa Transform

## Objetivos alcanzados

- Desarrollo inicial de `transform.py`.
- Lectura del JSON almacenado en `data/raw`.
- Inspección de la estructura del JSON.
- Identificación de los campos que alimentarán cada dimensión.

## Dimensiones identificadas

- Empresa
- Puesto
- Fecha
- Ubicación
- Skills
- Tipo de trabajo

## Decisiones tomadas

No transformar directamente hacia SQL Server.

Primero construir estructuras temporales en memoria para posteriormente cargarlas mediante `load.py`.

## Lecciones aprendidas

La transformación debe mantenerse desacoplada del almacenamiento.

---

# Día 5 - Enriquecimiento de datos

## Objetivos alcanzados

Creación de `skill_mapper.py`.

## Implementación

Se construyó el diccionario:

```
TECHNOLOGY_MAP
```

para clasificar automáticamente habilidades en categorías tecnológicas.

Ejemplos:

- Python → Programming
- SQL → Database
- Docker → DevOps
- Power BI → Business Intelligence

## Integración

Se implementó la función:

```python
classify_skill()
```

para enriquecer automáticamente cada skill encontrada en el JSON.

## Decisiones tomadas

Mantener el diccionario en un archivo independiente para facilitar su mantenimiento.

## Lecciones aprendidas

La etapa Transform no solo limpia datos; también agrega conocimiento de negocio mediante procesos de enriquecimiento.

---

# Día 6 - Refactorización del proceso Transform

## Objetivos alcanzados

- Inicio del procesamiento de las 100 ofertas laborales.
- Definición de las estructuras temporales que representan las tablas del modelo dimensional.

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

## Decisiones de diseño

Utilizar diccionarios para construir las dimensiones y evitar registros duplicados antes de asignar identificadores.

Mantener listas para:

- FactJobs
- BridgeJobSkill

## Próximos pasos

- Implementar las funciones:
  - process_company()
  - process_position()
  - process_location()
  - process_remote_type()
  - process_skills()
  - process_fact_job()
- Recorrer las 100 ofertas.
- Poblar completamente las estructuras en memoria.
- Implementar `load.py`.

# Día 7 - Finalización de la etapa Transform

## Objetivos alcanzados

- Finalización de `transform.py`.
- Integración de `skill_extractor.py` para detectar habilidades a partir del título, la descripción y las etiquetas de cada oferta laboral.
- Integración de `category_mapper.py` para clasificar automáticamente las ofertas según su área profesional.
- Integración de `remote_mapper.py` para identificar el tipo de modalidad laboral (Remote, Hybrid u On-site).
- Eliminación de relaciones duplicadas durante la generación de `BridgeJobSkill`.
- Generación automática de todos los archivos JSON procesados en la carpeta `data/processed`.

## Resultados obtenidos

Se generaron correctamente los siguientes archivos procesados:

- dim_company.json
- dim_position.json
- dim_location.json
- dim_category.json
- dim_remote_type.json
- dim_date.json
- dim_technology.json
- dim_skill.json
- fact_jobs.json
- bridge_job_skill.json

### Estadísticas del procesamiento

- Empresas únicas: **93**
- Posiciones únicas: **100**
- Ubicaciones únicas: **85**
- Categorías: **5**
- Tipos de modalidad: **3**
- Tecnologías: **8**
- Skills identificadas: **20**
- Relaciones Job-Skill: **181**
- Ofertas procesadas: **100**

## Problemas encontrados

- Las categorías y modalidades laborales permanecían clasificadas como **Unknown**.
- Se generaban registros duplicados en la tabla puente `BridgeJobSkill`.
- La extracción basada únicamente en las etiquetas de Remote OK limitaba significativamente la detección de habilidades.

## Soluciones aplicadas

- Desarrollo de clasificadores automáticos para categorías y modalidades laborales.
- Implementación de un extractor de habilidades basado en procesamiento de texto utilizando el título, descripción y etiquetas de cada oferta.
- Incorporación de un mecanismo para evitar la creación de relaciones duplicadas entre ofertas y habilidades durante la transformación.

## Decisiones de diseño

- Separar la lógica de clasificación en módulos independientes (`skill_extractor.py`, `category_mapper.py` y `remote_mapper.py`) para facilitar el mantenimiento y la reutilización del código.
- Centralizar toda la lógica de enriquecimiento de datos dentro de la etapa **Transform**, manteniendo desacopladas las etapas de extracción y carga.

## Lecciones aprendidas

- La etapa **Transform** no solo limpia información; también permite enriquecer los datos mediante reglas de negocio que aumentan significativamente su valor analítico.
- Modularizar la lógica de clasificación hace que el pipeline sea más mantenible y escalable.

## Próximo objetivo

- Implementar la etapa **Load** para poblar automáticamente el Data Warehouse en SQL Server.
- Validar la integridad del modelo dimensional antes de iniciar la construcción del dashboard en Power BI.

---

# Día 8 - Implementación de la etapa Load y auditoría del Data Warehouse

## Objetivos alcanzados

- Desarrollo completo de `load.py`.
- Carga automática de todas las dimensiones hacia SQL Server.
- Resolución de la carga de `DimSkill` mediante la asignación automática de claves foráneas hacia `DimTechnology`.
- Carga de la tabla de hechos `FactJobs`.
- Carga completa de la tabla puente `BridgeJobSkill`.
- Ejecución de consultas de auditoría para validar la consistencia del Data Warehouse.

## Resultados obtenidos

### Registros cargados

- FactJobs: **100**
- DimCompany: **93**
- DimPosition: **100**
- DimDate: **4**
- DimLocation: **85**
- DimCategory: **5**
- DimRemoteType: **3**
- DimTechnology: **8**
- DimSkill: **20**
- BridgeJobSkill: **181**

### Validaciones realizadas

Las consultas de auditoría confirmaron:

- Ausencia de registros duplicados en las dimensiones.
- Integridad referencial entre todas las tablas del modelo dimensional.
- Ausencia de claves foráneas huérfanas.
- Asociación correcta de todas las ofertas con empresas, posiciones, fechas, ubicaciones, categorías y modalidades laborales.
- Funcionamiento correcto de la clasificación automática de tecnologías, habilidades y categorías.

## Problemas encontrados

- Error durante la carga de `DimSkill` debido a inconsistencias entre el nombre del atributo generado en la transformación y el esperado durante la carga.
- Violaciones de llave primaria provocadas por relaciones duplicadas en `BridgeJobSkill`.

## Soluciones aplicadas

- Ajuste del proceso de carga para utilizar correctamente el atributo `TechnologyCategoryName`.
- Verificación de los mapas de búsqueda (lookup maps) antes de cargar las dimensiones dependientes.
- Eliminación de relaciones duplicadas durante la etapa **Transform**.
- Recarga completa de la base de datos para validar el funcionamiento integral del pipeline ETL.

## Decisiones de diseño

- Resolver las claves sustitutas (`IDENTITY`) durante la etapa **Load** mediante mapas de búsqueda obtenidos desde SQL Server.
- Mantener el proceso de carga independiente de la transformación para facilitar futuras cargas incrementales.

## Lecciones aprendidas

- La etapa **Load** no finaliza cuando los registros son insertados; es indispensable validar la calidad, consistencia e integridad del Data Warehouse.
- Un proceso ETL confiable requiere auditorías posteriores a la carga para garantizar que los datos puedan ser utilizados con seguridad en modelos analíticos y dashboards.

## Próximo objetivo

- Conectar SQL Server con Power BI.
- Construir el modelo semántico.
- Desarrollar el dashboard ejecutivo de **DataHire Intelligence** con indicadores orientados al análisis del mercado laboral.

# Día 9 - Integración con Power BI y desarrollo del dashboard analítico

## Objetivos alcanzados

 - Conexión del Data Warehouse de DataHire Intelligence con Power BI.
 - Construcción y validación del modelo semántico utilizando el esquema dimensional almacenado en SQL Server.
 - Desarrollo de visualizaciones orientadas al análisis de la demanda laboral.
 - Creación de indicadores para analizar categorías, habilidades, tecnologías, empresas, modalidades de trabajo y ubicaciones.
- Identificación y corrección de inconsistencias en la dimensión de ubicaciones.
- Validación de los datos cargados en SQL Server antes de utilizarlos en el dashboard.
- Implementación de indicadores KPI para el dashboard ejecutivo.

## Resultados obtenidos

Validación final del Data Warehouse

Después de realizar una recarga completa del pipeline ETL, se verificó la consistencia de los datos mediante consultas de auditoría.

### Los resultados obtenidos fueron:

 - FactJobs: 100
 - Jobs únicos: 100
 - DimLocation: 87
 - DimSkill: 15
 - BridgeJobSkill: 64

La validación confirmó que las 100 ofertas procesadas se encuentran almacenadas correctamente y que no existen duplicados de JobID.

## Visualizaciones desarrolladas

Se construyeron visualizaciones para analizar diferentes dimensiones del mercado laboral:

   - Demanda de vacantes por categoría.
   - Habilidades más demandadas.
   - Tecnologías más demandadas.
   Ofertas por empresa.
   - Análisis de Recruitment Insights.
   - Distribución por tipo de trabajo remoto.
   - Distribución geográfica de las ofertas por ciudad.
   - Top 10 de ciudades según número de vacantes.

En el análisis geográfico, Anupgarh presentó la mayor cantidad de vacantes dentro de la muestra, con 4 ofertas.

## Análisis de modalidad de trabajo

La distribución actual de las ofertas por modalidad fue:

   - Unknown: 96
   - Remote: 3
   - Hybrid: 1

Por lo tanto, se identificaron 4 vacantes con modalidad Remote o Hybrid.

Debido a que el 96% de las ofertas no especifica la modalidad laboral, se determinó que este indicador debe interpretarse con cautela y no utilizarse como representación definitiva de la proporción de trabajo remoto del mercado.

## Indicadores KPI

Se definieron indicadores para presentar una visión general del dataset:

 - Total Vacancies: 100
 - Companies: 87
 - Skills Identified: 15
 - Remote / Hybrid Vacancies: 4


## Problemas encontrados

 - La dimensión DimLocation presentaba inconsistencias entre la ubicación almacenada en FactJobs y la utilizada como clave en DimLocation.
 - Algunas ubicaciones provenientes de RemoteOK contenían únicamente una ciudad seguida de una coma, mientras que otras contenían cadenas con múltiples componentes geográficos.
 - Se produjo un error durante la carga de FactJobs debido a diferencias entre valores como "Thunder Bay," y "Thunder Bay".
 - Posteriormente se identificó el mismo problema con ubicaciones compuestas, como "New York, New York, New York, United States".
 - El campo de modalidad laboral presentó una alta proporción de valores Unknown, limitando la interpretación del análisis de trabajo remoto.

## Soluciones aplicadas

 - Se modificó la función get_or_create_location() durante la etapa Transform para normalizar las ubicaciones.
 - Se estableció una clave basada en la ciudad para mantener consistencia entre DimLocation y FactJobs.
 - Se eliminaron espacios y comas innecesarias de las ubicaciones mediante operaciones de normalización.
 - Se modificó load.py para utilizar City como atributo de búsqueda de DimLocation.
 - Se ajustó el proceso de generación de location_map para utilizar valores normalizados.
 - Se incorporó rollback() al manejo de errores de load.py, evitando cargas parciales en SQL Server cuando ocurre una excepción durante el proceso.
 - Se realizó una recarga completa del Data Warehouse después de aplicar las correcciones.
 - Se verificó que el proceso load.py finalizara exitosamente y que las tablas principales contaran con los registros esperados.

 - En Power BI se excluyeron los valores Unknown de los análisis geográficos para evitar que los valores desconocidos dominaran las visualizaciones.

## Decisiones de diseño
 - Mantener la normalización de ubicaciones en la etapa Transform, evitando realizar correcciones manuales directamente en Power BI.
 - Utilizar City como clave de búsqueda para asociar las ofertas con DimLocation.
 - Mantener los valores Unknown cuando la fuente original no proporciona suficiente información, evitando inventar o inferir datos geográficos.
 - Utilizar filtros Top N para limitar los análisis geográficos a las ciudades con mayor número de vacantes.
 - Presentar la alta cantidad de valores Unknown en la modalidad laboral como una limitación de calidad de datos, en lugar de interpretar esos registros como una modalidad específica.
 - Utilizar medidas DAX para generar los indicadores KPI de forma dinámica a partir del modelo semántico.
 - Mantener la separación entre el Data Warehouse y la capa de visualización, utilizando Power BI como capa analítica sobre los datos almacenados en SQL Server.

## Lecciones aprendidas
 - La integración con una herramienta de visualización permite identificar problemas de calidad de datos que pueden no ser evidentes durante las primeras etapas del ETL.
 - La consistencia entre las claves utilizadas en las dimensiones y las tablas de hechos es fundamental para que las relaciones del modelo funcionen correctamente.
 - Los datos desconocidos no deben eliminarse automáticamente; deben conservarse cuando representan una limitación real de la fuente y documentarse adecuadamente.
 - Las visualizaciones deben construirse a partir de medidas dinámicas para evitar resultados estáticos y facilitar futuras actualizaciones del dataset.
 - Un dashboard analítico debe considerar las limitaciones de los datos antes de convertir los resultados en conclusiones de negocio.
 - La etapa de visualización también funciona como mecanismo de validación del proceso ETL, ya que permite detectar inconsistencias en las relaciones, dimensiones y valores categóricos.

## Próximo objetivo

 - Finalizar el diseño visual del dashboard ejecutivo de DataHire Intelligence.
 - Revisar y validar todos los indicadores y visualizaciones desarrollados en Power BI.
- Documentar las principales conclusiones obtenidas del análisis del mercado laboral.
-  Preparar el proyecto para su migración e integración con Databricks.
 - Organizar y publicar el código fuente y la documentación del proyecto en GitHub.

# Día 9 - Implementación de arquitectura Medallion y capa analítica Gold en Databricks

## Objetivos alcanzados

* Integración de los datos procesados del proyecto DataHire Intelligence en Databricks.
* Implementación de la arquitectura Medallion mediante las capas **Bronze, Silver y Gold**.
* Carga de los archivos JSON procesados desde `data/processed`.
* Validación de la estructura y tipificación de los datos en Bronze.
* Implementación de procesos de limpieza, normalización y validación en Silver.
* Construcción de datasets analíticos orientados a preguntas de negocio en Gold.
* Persistencia de los datasets Gold como tablas Delta.
* Validación de los resultados y conteos de las diferentes capas.

## Capa Bronze

Se cargaron los archivos JSON provenientes de la etapa de transformación del pipeline ETL.

Durante la carga fue necesario utilizar la opción `multiline` para procesar correctamente los archivos JSON debido a la estructura de los documentos.

La capa Bronze conserva los datos provenientes de la etapa anterior sin realizar transformaciones analíticas significativas.

## Capa Silver

Se realizó la preparación de los datos para consumo analítico mediante:

* Conversión de tipos de datos.
* Normalización de campos.
* Limpieza de valores.
* Validación de identificadores.
* Detección de registros duplicados.
* Validación de valores nulos.
* Validación de relaciones entre ofertas y habilidades.
* Verificación de categorías y tecnologías.

### Resultados de calidad

* Registros Silver: **100**
* JobIDs duplicados: **0**
* Registros nulos: **0**
* Ofertas sin salario: **99**
* Ofertas con salario: **1**
* Empresas cargadas: **87**
* Empresas duplicadas: **0**
* Empresas con nombre vacío o nulo: **0**
* Ubicaciones cargadas: **87**
* Ciudades desconocidas: **2**
* Países desconocidos: **87**
* Categorías cargadas: **3**
* Categorías duplicadas: **0**
* Categorías nulas o vacías: **0**
* Tipos de modalidad laboral: **3**
* Skills cargadas: **15**
* Skills duplicadas: **0**
* Skills sin categoría tecnológica: **0**
* Skills con categoría tecnológica inválida: **0**
* Relaciones Job-Skill: **64**
* Relaciones Job-Skill duplicadas: **0**
* Relaciones con JobID inexistente: **0**
* Relaciones con Skill inexistente: **0**

## Capa Gold

Se construyeron datasets orientados al consumo analítico y a la generación de indicadores de negocio.

### Datasets generados

* `gold_job_overview`
* `gold_skills_demand`
* `gold_technology_demand`
* `gold_category_demand`
* `gold_remote_demand`
* `gold_location_demand`
* `gold_salary_analysis`
* `gold_kpi_summary`

### Principales resultados

#### Skills con mayor demanda

* `finance`: **21**
* `marketing`: **14**
* `excel`: **7**
* `sales`: **6**
* `typescript`: **4**

La categoría tecnológica con mayor demanda fue:

* `Finance`: **21**

#### Demanda por categoría

* `Other`: **81**
* `Software Development`: **15**
* `Marketing`: **4**

Total de ofertas analizadas: **100**

#### Modalidad laboral

* `Unknown`: **96**
* `Remote`: **3**
* `Hybrid`: **1**

Total de ofertas analizadas: **100**

#### Ubicaciones con mayor cantidad de ofertas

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

Debido a que la fuente presenta ubicaciones con diferentes niveles geográficos, el campo fue tratado como `Location` y no exclusivamente como ciudad.

#### Análisis salarial

Solamente **1 de las 100 ofertas** contiene información salarial.

* Salario mínimo registrado: **50,000**
* Salario máximo registrado: **210,000**

Debido a la baja disponibilidad de información salarial, estos valores no se consideran representativos del mercado laboral completo.

## Executive KPI Summary

Se creó `gold_kpi_summary` para consolidar los principales indicadores del proyecto.

| Indicador           | Resultado |
| ------------------- | --------: |
| Total de ofertas    |   **100** |
| Empresas            |    **87** |
| Posiciones          |   **100** |
| Ubicaciones         |    **87** |
| Ofertas con salario |     **1** |
| Ofertas sin salario |    **99** |
| Ofertas Remote      |     **3** |
| Ofertas Hybrid      |     **1** |

## Persistencia de datos

Los datasets Gold fueron almacenados como tablas Delta en Databricks.

Se verificó que las tablas fueran persistentes y no temporales.

Tablas Gold creadas:

* `gold_job_overview`
* `gold_skills_demand`
* `gold_technology_demand`
* `gold_category_demand`
* `gold_remote_demand`
* `gold_location_demand`
* `gold_salary_analysis`
* `gold_kpi_summary`

## Problemas encontrados

* Error inicial al leer los archivos JSON debido a su estructura multiline.
* Error de referencia de variables durante la construcción de algunos DataFrames Gold.
* Necesidad de importar explícitamente funciones de agregación como `min` y `max`.
* Existencia de valores desconocidos en determinados atributos provenientes de la fuente original.

## Soluciones aplicadas

* Uso de `multiline=True` durante la lectura de los archivos JSON.
* Revisión del orden de ejecución de las celdas del notebook.
* Corrección de imports de funciones de PySpark.
* Validación sistemática de los resultados antes de persistir las tablas Gold.
* Conservación de los valores desconocidos cuando no existía información suficiente para inferir un valor correcto.

## Decisiones de diseño

* Implementar una arquitectura Medallion para separar datos originales, datos preparados y datos orientados al análisis.
* Mantener Bronze como representación de los datos de entrada.
* Utilizar Silver para calidad, limpieza y normalización.
* Utilizar Gold exclusivamente para datasets orientados a preguntas de negocio.
* Persistir Gold como tablas Delta para facilitar su reutilización por herramientas analíticas.
* No imputar artificialmente información salarial o geográfica que no estaba disponible en la fuente.

## Lecciones aprendidas

* La arquitectura Medallion permite separar claramente las responsabilidades de cada etapa del procesamiento.
* La calidad de los datos debe evaluarse antes de generar indicadores de negocio.
* Los valores faltantes no deben ser reemplazados arbitrariamente cuando pueden alterar la interpretación de los resultados.
* Una capa Gold debe responder preguntas concretas del negocio y no limitarse a replicar las tablas de Silver.
* La persistencia en Delta permite convertir resultados temporales de notebooks en activos de datos reutilizables.
* Las limitaciones de la fuente deben formar parte de la interpretación de los indicadores.

## Próximos objetivos

* Subir el proyecto completo a GitHub.
* Revisar y mejorar el dashboard de Power BI.
* Documentar la arquitectura completa del proyecto.
* Realizar una implementación acotada de Microsoft Fabric para complementar la experiencia adquirida con Databricks.
* Preparar los conocimientos fundamentales de Google Cloud y BigQuery para el cuestionario técnico.
* Preparar la defensa técnica de DataHire Intelligence para la entrevista.
