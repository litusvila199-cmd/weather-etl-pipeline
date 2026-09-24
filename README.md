# 🌦️ Weather ETL Pipeline

## Descripción

Este proyecto es un pipeline ETL (Extract, Transform, Load) de extremo a extremo construido con Python.

El pipeline extrae datos meteorológicos de la API de Open-Meteo, almacena los archivos JSON sin procesar localmente y en Amazon S3, transforma los datos utilizando pandas, exporta los datos procesados como un archivo CSV y, finalmente, los carga en PostgreSQL.

El flujo de trabajo está orquestado con Apache Airflow, simulando un pipeline de Data Engineering basado en un escenario real.

Este proyecto se ha desarrollado para practicar conceptos de Data Engineering, incluyendo:

- Pipelines ETL
- Transformación de datos
- Almacenamiento en la nube (Amazon S3)
- Bases de datos relacionales (PostgreSQL)
- Orquestación de flujos de trabajo con Apache Airflow
- Logging
- Git y GitHub

---

# Arquitectura

```text
                    Apache Airflow
                           │
                           ▼
                  Weather ETL Pipeline
                           │
                           ▼
                Open-Meteo Weather API
                           │
                           ▼
                  Extract Weather Data
                           │
                           ▼
                Save Raw JSON Locally
                           │
                           ▼
                 Upload JSON to Amazon S3
                           │
                           ▼
                Transform Data with Pandas
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
         Export CSV             Load into PostgreSQL
```

Los datos meteorológicos sin procesar se almacenan en Amazon S3 para simular una capa de Data Lake antes de ser transformados y cargados en PostgreSQL.

---

# Tecnologías

| Tecnología | Propósito |
|------------|-----------|
| Python | Construir el pipeline ETL |
| Requests | Extraer datos de la API |
| Pandas | Transformar los datos |
| PostgreSQL | Almacenar los datos meteorológicos procesados |
| SQLAlchemy | Conectar Python con PostgreSQL |
| SQL | Consultar la base de datos |
| Amazon S3 | Almacenar los archivos JSON sin procesar |
| Boto3 | Subir archivos a S3 |
| Apache Airflow | Orquestar el flujo de trabajo ETL |
| Logging | Monitorizar la ejecución del pipeline |
| Git | Control de versiones |
| GitHub | Alojar el proyecto |

---

# Estructura del proyecto

```text
weather-etl-pipeline/
│
├── airflow/
│   ├── dags/
│   │   └── weather_dag.py
│   ├── logs/
│   ├── airflow.cfg
│   └── airflow.db
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── aws/
│   │   ├── __init__.py
│   │   └── s3.py
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── logger.py
│   └── main.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

---

# Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/<your-username>/weather-etl-pipeline.git

cd weather-etl-pipeline
```

---

## 2. Crear un entorno virtual

```bash
python -m venv .venv
```

---

## 3. Activar el entorno virtual

### Linux / macOS

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

## 4. Instalar las dependencias