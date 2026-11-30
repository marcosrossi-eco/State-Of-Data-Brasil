# -*- coding: utf-8 -*-
"""Utilitários compartilhados entre as camadas Bronze, Silver e Gold."""

from typing import List

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F


def get_spark() -> SparkSession:
    from .spark_session import spark

    return spark


def df_from_bronze(spark: SparkSession, year: int) -> DataFrame:
    """Lê a tabela Bronze (Parquet) catalogada no Glue Data Catalog."""
    return spark.read.format("parquet").load(f"s3a://tech-challenger-datalake/bronze/state-of-data/state_of_data_{year}")


def clean_column_names(df: DataFrame) -> DataFrame:
    """Normaliza nomes de colunas (trim, lowercase, regras de nomenclatura)."""
    cols = []
    for c in df.columns:
        key = (
            c.strip()
            .replace("(", "")
            .replace(")", "")
            .replace("'", "")
            .replace("?", "")
            .replace(" ", "_")
            .replace("/", "_")
        )
        cols.append((c, key))
    return df
