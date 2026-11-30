# Indicadores e Metricas — Tech Challenge State of Data Brasil

Metricas derivadas das tabelas Gold para sustentar o material executivo e a storytelling.

## 1. Como esta estruturado o mercado brasileiro de dados?

**Tabela-fonte:** `gold.tb_mercado_<ano>`

| Indicador | Descricao |
|---|---|
| `total_respondentes` | Quantidade de profissionais de dados entrevistados na pesquisa |
| `total_analytics_engineer` | Empresas em que havia Analytics Engineer no time de dados |
| `total_engenharia_dados` | Empresas com time de Engenharia de Dados |
| `total_analista_dados` | Empresas com time de Analista de Dados |
| `total_cientista_dados` | Empresas com time de Cientista de Dados |
| `total_dba` | Empresas com time de DBA |
| `total_analista_bi` | Empresas com time de Analista de BI |
| `total_arquiteto_dados` | Empresas com time de Arquiteto de Dados |
| `total_data_product_manager` | Empresas com time de DPM |
| `total_business_analyst` | Empresas com time de Business Analyst |
| `total_ml_engineer_ai` | Empresas com time de ML/AI Engineer |

## 2. Quais perfis profissionais sao mais valorizados?

**Tabela-fonte:** `gold.tb_mercado_<ano>`

- Ranking por recorrencia de times de dados (Analytics Engineer, Engenharia de Dados, Analista de Dados, Cientista de Dados, BI, Arquitetura).
- Complemento: `2.f_cargo_atual` (cargo atual do entrevistado) e `3.b_cargos_no_time_de_dados_da_empresa`.

## 3. Cenario de diversidade de genero

**Tabela-fonte:** `gold.tb_diversidade_genero_<ano>`

- Distribuicao por `genero` com decomposicao por time de dados (flags `3.b.*`).
- Indicador central: percentual de profissionais de dados do sexo feminino.

## 4. Adocao de tecnologias

**Tabela-fonte:** `gold.tb_adocao_tec_<ano>`

- Linguagens: `Python`, `SQL`, `R`, `Java`, `JavaScript`, `C/C++/C#`, `Julia`, `Scala`.
- Bancos: BigQuery, PostgreSQL, SQL Server, Snowflake, Databricks, Redshift, Athena, S3.
- Cloud: AWS, GCP, Azure.
- BI: PowerBI, Tableau, Looker, Metabase, Qlik, etc.
- ETL: Scripts Python, Airflow, Glue, Fivetran, Stitch, Dataflow.

## 5. Indice de adocao de IA e impacto

**Tabela-fonte:** `gold.tb_adocao_ia_<ano>`

| Indicador | Descricao |
|---|---|
| `pct_prioridade_ia` | % de empresas que consideram IA/LLM prioridade |
| `pct_visivel_ia` | % de empresas com uso declarado |
| `pct_empresas_com_resultados` | % de empresas com resultados positivos/projetos |
| `pct_colaboradores_usando_ia` | % de colaboradores usando IA |
| `pct_uso_chatgpt_copilot` | % de profissionais usando ChatGPT/Copilot |

## 6. Diferencas por regiao / senioridade / modelo de trabalho

**Tabela-fonte:** `gold.tb_diferencas_<ano>`

- Agrupamento por `regiao` (`1.i.2_regiao_onde_mora`), `nivel` (`2.g_nivel`) e `modelo_trabalho_atual` (`2.q_modelo_de_trabalho_atual`).

## 7. Oportunidades e desafios

**Tabelas-fonte:** Silver (`3.d_desafios_como_gestor`, `5.a_objetivo_na_area_de_dados`).

- Principais desafios de gestores de times de dados.
- Objetivos/oportunidades declaradas pelos profissionais.

---

## Próximos passos de implementação

1. Criar os Glue Jobs no AWS Academy Lab a partir de `glue_jobs/`.
2. Subir as variaveis de ambiente (`SURVEY_YEAR`, `SURVEY_LABEL`).
3. Rodar o pipeline completo: Bronze -> Silver -> Gold.
4. Criar queries no Athena sobre as tabelas Gold.
5. Gerar graficos em `outputs/` a partir de `notebooks/04_insights_visao_geral.ipynb`.
6. Montar material executivo (PPT/PDF) com storytelling.
