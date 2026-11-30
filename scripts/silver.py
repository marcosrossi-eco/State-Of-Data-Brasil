# -*- coding: utf-8 -*-
"""
Camada Silver - Tech Challenge State of Data Brasil.

Limpeza, tratamento de nulos, padronizacao de tipos e catalogacao (Glue Data Catalog).

Regra de ouro da Silver: os dados ja foram ingeridos na Bronze sem alteracao;
aqui aplicamos apenas as regras de qualidade e padronizacao necessarias para a
camada analitica.
"""

from typing import Dict, List

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from .spark_session import spark

TRUE_VALUES = ("TRUE", "T", "1", "SIM", "S", "YES", "Y")
FALSE_VALUES = ("FALSE", "F", "0", "NAO", "N", "NO", "NÃO")


def to_boolean(col_name: str) -> str:
    """Expressao Spark SQL que normaliza uma coluna de resposta booleana."""
    return (
        F.when(
            F.upper(F.trim(F.col(f"`{col_name}`"))).isin(TRUE_VALUES),
            F.lit(True),
        ).otherwise(
            F.when(
                F.upper(F.trim(F.col(f"`{col_name}`"))).isin(FALSE_VALUES),
                F.lit(False),
            ).otherwise(F.lit(None))
        )
    )


def clean(year: int, df: DataFrame) -> DataFrame:
    """Aplica as regras de limpeza da camada Silver."""
    # 1. Trim de todos os campos (Bronze leu tudo como VARCHAR)
    df = df.select([F.trim(F.col(f"`{c}`")).alias(c) for c in df.columns])

    # 2. Metadado de ano de pesquisa (provenance)
    df = df.withColumn("survey_year", F.lit(year))

    # 3. Normalizacao de colunas logicas (booleanas)
    boolean_columns: List[str] = []
    if year == 2023:
        boolean_columns = [
            "1.d_PCD",
            "1.g_vive_no_brasil",
            "2.d_atua_como_gestor",
            "2.q_empresa_passou_por_layoff_em_2023",
        ]
    elif year == 2024:
        boolean_columns = [
            "1.d_PCD",
            "1.g_vive_no_brasil",
            "2.d_atua_como_gestor",
            "2.q_empresa_passou_por_layoff_em_2024",
        ]
    else:
        boolean_columns = [
            "1.d_pcd",
            "1.g_vive_no_brasil",
            "2.d_atua_como_gestor",
            "2.p_empresa_passou_por_layoff_em_2025",
            "2.m_participou_de_entrevistas_ultimos_6m",
            "2.n_planos_de_mudar_de_emprego_6m",
            "3.e_ai_generativa_e_llm_é_uma_prioridade?",
        ]

    for col_name in boolean_columns:
        if col_name in df.columns:
            df = df.withColumn(col_name, to_boolean(col_name))

    # 4. Flags de times de dados (pergunta 3.b): nomeada de forma amigavel + tipo logico
    flag_map = {
        "3.b.1_Analytics Engineer": "analytics_engineer",
        "3.b.2_Engenharia de Dados/Data Engineer": "engenharia_dados",
        "3.b.3_Analista de Dados/Data Analyst": "analista_dados",
        "3.b.4_Cientista de Dados/Data Scientist": "cientista_dados",
        "3.b.5_Database Administrator/DBA": "dba",
        "3.b.6_Analista de Business Intelligence/BI": "analista_bi",
        "3.b.7_Arquiteto de Dados/Data Architect": "arquiteto_dados",
        "3.b.8_Data Product Manager/DPM": "data_product_manager",
        "3.b.9_Business Analyst": "business_analyst",
        "3.b.10_ML Engineer/AI Engineer": "ml_engineer_ai",
    }
    for flag, new_name in flag_map.items():
        if flag in df.columns:
            df = df.withColumn(
                new_name,
                to_boolean(flag),
            )

    # 5. Tratamento de nulos nas colunas de resposta
    df = df.dropna(how="all")

    # 6. Deduplicacao por token de respondente
    token_col = "0.a_token" if "0.a_token" in df.columns else None
    if token_col:
        df = df.dropDuplicates([token_col])

    return df


def write_silver(year: int, df: DataFrame) -> DataFrame:
    """Grava a tabela Silver (Parquet) e a registra no Glue Data Catalog."""
    from .config import LOCAL_MODE, silver_path

    path = silver_path(year)
    df.write.mode("overwrite").parquet(path)

    if LOCAL_MODE:
        return df

    spark.sql(
        f"""
        CREATE TABLE IF NOT EXISTS data_analytics.silver.state_of_data_{year}
        USING PARQUET
        LOCATION 's3a://tech-challenger-datalake/silver/state-of-data/state_of_data_{year}'
        """
    )
    return df
