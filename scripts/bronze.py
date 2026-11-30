# -*- coding: utf-8 -*-
"""
Camada Bronze - Tech Challenge State of Data Brasil.

Ingestao dos dados brutos (CSV) para o S3 (simulacao via S3A) e gravacao em
Parquet no prefixo `bronze/`, alem de registro da tabela no Glue Data Catalog.

Regra de ouro da Bronze: NAO aplicar nenhuma transformacao de negocio,
apenas persistir o arquivo em seu estado original.
"""

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from .config import bronze_path, source_path
from .spark_session import spark


def read_raw(year: int, source_file: str = None) -> DataFrame:
    """Lê o arquivo CSV bruto da pesquisa State of Data."""
    path = source_file if source_file else source_path(year)
    return (
        spark.read.format("csv")
        .option("header", "true")
        .option("all_varchar", "true")
        .option("sep", ",")
        .load(path)
    )


def ingest(year: int) -> DataFrame:
    """Ingestao Bronze -> Parquet (local ou S3)."""
    df = read_raw(year)
    df = df.select([F.col(f"`{c}`").alias(c) for c in df.columns])
    df.write.mode("overwrite").parquet(bronze_path(year))
    return df


def register_bronze_table(year: int) -> None:
    """Cria/atualiza a tabela no Glue Data Catalog (AWS) - no-op em local."""
    from .config import LOCAL_MODE

    if LOCAL_MODE:
        return

    spark.sql(
        f"""
        CREATE TABLE IF NOT EXISTS data_analytics.bronze.state_of_data_{year}
        USING PARQUET
        LOCATION 's3a://tech-challenger-datalake/bronze/state-of-data/state_of_data_{year}'
        """
    )
