# -*- coding: utf-8 -*-
"""
Camada Gold - Tech Challenge State of Data Brasil.

Criacao das tabelas analiticas agregadas (prontas para consumo) via Spark SQL,
respondendo as perguntas estrategicas de negocio sobre o mercado brasileiro de dados.

Tabelas Gold geradas:
    - gold.tb_mercado_<ano>            -> Como esta estruturado o mercado brasileiro de dados?
    - gold.tb_diversidade_genero_<ano> -> Cenario de diversidade de genero nas carreiras de dados
    - gold.tb_adocao_tec_<ano>         -> Quais tecnologias apresentam maior adocao?
    - gold.tb_adocao_ia_<ano>          -> Indice de adocao de Inteligencia Artificial
    - gold.tb_diferencas_<ano>         -> Diferencas por regiao / senioridade / modelo de trabalho
"""

from typing import List

from .config import gold_path, silver_path
from .spark_session import spark

GOLD_PREFIX = "s3a://tech-challenger-datalake/gold/state-of-data"


def _write_gold(table_name: str, query: str) -> None:
    spark.sql(f"CREATE TABLE IF NOT EXISTS data_analytics.gold.{table_name} USING PARQUET LOCATION '{gold_path()}/{table_name}' AS {query}")


def build_gold(year: int, survey_year_label: str) -> None:
    """Executa as agregacoes Gold para o ano de pesquisa informado."""
    silver_table = f"data_analytics.silver.state_of_data_{year}"

    # ------------------------------------------------------------------
    # GOLD 1 - Estrutura do mercado brasileiro de dados
    # ------------------------------------------------------------------
    _write_gold(
        f"tb_mercado_{year}",
        f"""
        SELECT
            '{survey_year_label}' AS survey_year,
            COUNT(*) AS total_respondentes,
            SUM(CASE WHEN analytics_engineer = TRUE THEN 1 ELSE 0 END) AS total_analytics_engineer,
            SUM(CASE WHEN engenharia_dados = TRUE THEN 1 ELSE 0 END) AS total_engenharia_dados,
            SUM(CASE WHEN analista_dados = TRUE THEN 1 ELSE 0 END) AS total_analista_dados,
            SUM(CASE WHEN cientista_dados = TRUE THEN 1 ELSE 0 END) AS total_cientista_dados,
            SUM(CASE WHEN dba = TRUE THEN 1 ELSE 0 END) AS total_dba,
            SUM(CASE WHEN analista_bi = TRUE THEN 1 ELSE 0 END) AS total_analista_bi,
            SUM(CASE WHEN arquiteto_dados = TRUE THEN 1 ELSE 0 END) AS total_arquiteto_dados,
            SUM(CASE WHEN data_product_manager = TRUE THEN 1 ELSE 0 END) AS total_data_product_manager,
            SUM(CASE WHEN business_analyst = TRUE THEN 1 ELSE 0 END) AS total_business_analyst,
            SUM(CASE WHEN ml_engineer_ai = TRUE THEN 1 ELSE 0 END) AS total_ml_engineer_ai
        FROM {silver_table}
        """,
    )

    # ------------------------------------------------------------------
    # GOLD 2 - Diversidade de genero nas carreiras de dados
    # ------------------------------------------------------------------
    _write_gold(
        f"tb_diversidade_genero_{year}",
        f"""
        SELECT
            '{survey_year_label}' AS survey_year,
            `1.b_genero` AS genero,
            COUNT(*) AS total_respondentes,
            SUM(CASE WHEN analytics_engineer = TRUE THEN 1 ELSE 0 END) AS total_analytics_engineer,
            SUM(CASE WHEN engenharia_dados = TRUE THEN 1 ELSE 0 END) AS total_engenharia_dados,
            SUM(CASE WHEN analista_dados = TRUE THEN 1 ELSE 0 END) AS total_analista_dados,
            SUM(CASE WHEN cientista_dados = TRUE THEN 1 ELSE 0 END) AS total_cientista_dados,
            SUM(CASE WHEN arquiteto_dados = TRUE THEN 1 ELSE 0 END) AS total_arquiteto_dados,
            SUM(CASE WHEN ml_engineer_ai = TRUE THEN 1 ELSE 0 END) AS total_ml_engineer_ai
        FROM {silver_table}
        GROUP BY `1.b_genero`
        """,
    )

    # ------------------------------------------------------------------
    # GOLD 3 - Adocao de tecnologias (linguagens, bancos, cloud, BI, ETL)
    # ------------------------------------------------------------------
    _write_gold(
        f"tb_adocao_tec_{year}",
        f"""
        WITH tecnologias(tecnologia) AS (
            SELECT 'Python'
            UNION ALL SELECT 'SQL'
            UNION ALL SELECT 'R'
            UNION ALL SELECT 'Java'
            UNION ALL SELECT 'JavaScript'
            UNION ALL SELECT 'C/C++/C#'
            UNION ALL SELECT 'Julia'
            UNION ALL SELECT 'Scala'
        )
        SELECT
            '{survey_year_label}' AS survey_year,
            tecnologia,
            SUM(CASE WHEN LOWER(TRIM(s.`4.c_linguagem_preferida`)) LIKE CONCAT('%', LOWER(t.tecnologia), '%') THEN 1 ELSE 0 END) AS adotantes
        FROM {silver_table} s
        CROSS JOIN tecnologias t
        GROUP BY '{survey_year_label}', tecnologia
        """,
    )

    # ------------------------------------------------------------------
    # GOLD 4 - Indice de adocao de Inteligencia Artificial
    # ------------------------------------------------------------------
    _write_gold(
        f"tb_adocao_ia_{year}",
        f"""
        SELECT
            '{survey_year_label}' AS survey_year,
            AVG(CASE WHEN LOWER(TRIM(s.`3.e_ai_generativa_e_llm_é_uma_prioridade?`)) IN ('TRUE', 'T', '1', 'SIM') THEN 1.0 ELSE NULL END) AS pct_prioridade_ia,
            AVG(CASE WHEN TRIM(s.`3.f_tipo_de_uso_de_ai_generativa_e_llm_na_empresa`) <> '' THEN 1.0 ELSE NULL END) AS pct_visivel_ia,
            AVG(CASE WHEN LOWER(s.`3.g_empresa_está_conseguindo_ter_bons_resultados_com_llms`) LIKE '%sim%' THEN 1.0 ELSE NULL END) AS pct_empresas_com_resultados,
            AVG(CASE WHEN TRIM(s.`4.i_tipo_de_uso_de_ai_generativa_e_llm_na_empresa`) <> '' THEN 1.0 ELSE NULL END) AS pct_colaboradores_usando_ia,
            AVG(CASE WHEN TRIM(s.`4.j_usa_chatgpt_ou_copilot_no_trabalho?`) <> '' THEN 1.0 ELSE NULL END) AS pct_uso_chatgpt_copilot
        FROM {silver_table} s
        """,
    )

    # ------------------------------------------------------------------
    # GOLD 5 - Diferencas por regiao / senioridade / modelo de trabalho
    # ------------------------------------------------------------------
    _write_gold(
        f"tb_diferencas_{year}",
        f"""
        SELECT
            '{survey_year_label}' AS survey_year,
            TRIM(s.`1.i.2_regiao_onde_mora`) AS regiao,
            TRIM(s.`2.g_nivel`) AS nivel,
            TRIM(s.`2.q_modelo_de_trabalho_atual`) AS modelo_trabalho_atual,
            COUNT(*) AS total_respondentes
        FROM {silver_table} s
        GROUP BY '{survey_year_label}', TRIM(s.`1.i.2_regiao_onde_mora`), TRIM(s.`2.g_nivel`), TRIM(s.`2.q_modelo_de_trabalho_atual`)
        """,
    )


def get_gold_tables(year: int) -> List[str]:
    return [
        f"tb_mercado_{year}",
        f"tb_diversidade_genero_{year}",
        f"tb_adocao_tec_{year}",
        f"tb_adocao_ia_{year}",
        f"tb_diferencas_{year}",
    ]
