"""
Configuração do projeto Tech Challenge - State of Data Brasil.

Simulação de ambiente AWS (S3 + Glue Jobs) com fallback para execução local.

Em ambiente AWS (AWS Academy Lab / Glue Job):
    RAW       -> s3a://<bucket>/raw/state-of-data/<arquivo>
    BRONZE    -> s3a://<bucket>/bronze/state-of-data/state_of_data_<ano>/
    SILVER    -> s3a://<bucket>/silver/state-of-data/state_of_data_<ano>/
    GOLD      -> s3a://<bucket>/gold/state-of-data/

Em ambiente local (desenvolvimento / sandbox):
    Os caminhos S3 sao resolvidos para caminhos locais (file:///) quando LOCAL_MODE = True.
"""

import os

BUCKET_NAME = "tech-challenger-datalake"
AWS_REGION = "us-east-1"

RAW_PREFIX = "raw/state-of-data"
BRONZE_PREFIX = "bronze/state-of-data"
SILVER_PREFIX = "silver/state-of-data"
GOLD_PREFIX = "gold/state-of-data"

GLUE_DATABASE = "data_analytics"

LOCAL_MODE = True  # True -> executa com caminhos locais (file:///) | False -> executa com s3a://

LOCAL_ROOT = "/Users/user/tech-challenge-state-of-data/data"
LOCAL_RAW_ROOT = "/Users/user/Desktop/H de dados"

SOURCE_FILES = {
    2023: "State of Data 2023.csv",
    2024: "State of Data 2024.csv",
    2025: "State of Data 2025-2026.csv",
}


def _to_uri(path: str) -> str:
    if LOCAL_MODE and path.startswith("s3a://"):
        rest = path[len("s3a://tech-challenger-datalake/"):]
        return f"file:///{LOCAL_ROOT}/{rest}"
    return path


def source_path(year: int) -> str:
    """Caminho de origem (S3 no AWS, file:// local)."""
    if LOCAL_MODE:
        return f"file://{LOCAL_RAW_ROOT}/{SOURCE_FILES[year]}"
    return _to_uri(f"s3a://{BUCKET_NAME}/{RAW_PREFIX}/{SOURCE_FILES[year]}")


def local_source_path(year: int) -> str:
    """Caminho de origem local (simulação S3 -> file)."""
    return f"file://{LOCAL_ROOT}/raw/state-of-data/{SOURCE_FILES[year]}"


def source_dir(year: int) -> str:
    """Diretório de origem (compatível com spark.read.csv(dir))."""
    return _to_uri(f"s3a://{BUCKET_NAME}/{RAW_PREFIX}/")


def bronze_path(year: int) -> str:
    """Tabela Bronze (Parquet) no S3."""
    return _to_uri(f"s3a://{BUCKET_NAME}/{BRONZE_PREFIX}/state_of_data_{year}")


def silver_path(year: int) -> str:
    """Tabela Silver (Parquet) no S3."""
    return _to_uri(f"s3a://{BUCKET_NAME}/{SILVER_PREFIX}/state_of_data_{year}")


def gold_path() -> str:
    """Diretório das tabelas Gold no S3."""
    return _to_uri(f"s3a://{BUCKET_NAME}/{GOLD_PREFIX}")


def table_name(layer: str, year: int) -> str:
    """Nome da tabela no Glue Data Catalog."""
    return f"{layer}.state_of_data_{year}"
