# Tech Challenge — State of Data Brasil | Big Data & Analytics

Solução completa de **Engenharia de Dados e Analytics** para o Tech Challenge, baseada no histórico
das 3 últimas pesquisas **State of Data Brasil** (Data Hackers x Bain).

## 🎯 Objetivo de negócio

A instituição financeira de grande porte quer expandir sua área de Dados, Analytics e Inteligência
Artificial. Este projeto fornece a evolução de dados necessária para:

- compreender o **mercado brasileiro de dados**;
- identificar **perfis profissionais mais valorizados**;
- avaliar o **cenário de diversidade de gênero**;
- mapear **tecnologias com maior adoção**;
- dimensionar o **índice de adoção de IA e seu impacto**;
- comparar **regiões, senioridades e modelos de trabalho**.

## 📁 Estrutura do Projeto

```
tech-challenge-state-of-data/
├── README.md
├── requirements.txt
├── .gitignore
├── data/                        # (local) simulacao do S3
│   └── raw/state-of-data/
├── scripts/
│   ├── config.py                # caminhos S3 / raw / bronze / silver / gold
│   ├── spark_session.py         # SparkSession (AWS Glue / local)
│   ├── bronze.py                # Ingestao -> Bronze (Parquet + Glue Catalog)
│   ├── silver.py                # Limpeza, nulos, tipos, dedup -> Silver (Parquet + Glue Catalog)
│   ├── gold.py                  # Agregacoes analiticas via Spark SQL -> Gold
│   └── utils.py
├── glue_jobs/
│   ├── glue_job_bronze.py      # AWS Glue Job - Bronze
│   ├── glue_job_silver.py      # AWS Glue Job - Silver
│   └── glue_job_gold.py        # AWS Glue Job - Gold
├── notebooks/
│   ├── 01_bronze_ingestion.ipynb
│   ├── 02_silver_limpeza.ipynb
│   ├── 03_gold_analytics.ipynb
│   └── 04_insights_visao_geral.ipynb
├── sql/
│   ├── 01_estrutura_mercado.sql
│   ├── 02_perfis_valorizados.sql
│   ├── 03_diversidade_genero.sql
│   ├── 04_adocao_tec.sql
│   ├── 05_adocao_ia.sql
│   ├── 06_diferencas.sql
│   └── 07_oportunidades_desafios.sql
├── docs/
│   ├── ARQUITETURA.md           # Arquitetura AWS / fluxo tecnico
│   └── INDICADORES.md           # Metricas e definicoes
└── outputs/                     # graficos gerados
```

## 🔄 Fluxo de Dados (resumo)

```
S3 Raw (State of Data <ano>.csv)
        |
        | Glue Job Bronze (Spark)
        v
S3 Bronze -> Glue Catalog (bronze.state_of_data_<ano>)
        |
        | Glue Job Silver (Spark)
        v
S3 Silver -> Glue Catalog (silver.state_of_data_<ano>)
        |
        | Glue Job Gold (Spark SQL / CTAS)
        v
S3 Gold -> Glue Catalog (gold.tb_*_<ano>)
        |
        | Athena / Glue Notebook / Spark SQL
        v
Insights + Graficos -> Material executivo
```

## 🚀 Como executar

### Local (desenvolvimento)
```bash
pip install -r requirements.txt
jupyter notebook notebooks/01_bronze_ingestion.ipynb
jupyter notebook notebooks/02_silver_limpeza.ipynb
jupyter notebook notebooks/03_gold_analytics.ipynb
jupyter notebook notebooks/04_insights_visao_geral.ipynb
```

### AWS (Glue Jobs)
```bash
aws glue start-job-run --job-name glue-job-bronze --arguments '{"SurveyYear": "2025"}'
aws glue start-job-run --job-name glue-job-silver --arguments '{"SurveyYear": "2025"}'
aws glue start-job-run --job-name glue-job-gold --arguments '{"SurveyYear": "2025", "SurveyLabel": "2025"}'
```

## 📊 Entregaveis

1. **Material executivo com DataViz e Storytelling** — gráficos em `outputs/` + narrativa em `docs/INDICADORES.md`.
2. **Diagrama de arquitetura AWS** — `docs/ARQUITETURA.md` + desenho no Draw.io (sugestao de layout na secao 4).
3. **Scripts e codigos** — `scripts/` (PySpark modular) e `notebooks/` (Glue), `sql/` (Spark SQL).

## 🔭 Perguntas de negocio respondidas

1. Como esta estruturado o mercado brasileiro de Dados?
2. Quais perfis profissionais sao mais valorizados pelo mercado?
3. Qual e o cenario de diversidade de genero nas carreiras de dados?
4. Quais tecnologias apresentam maior adocao entre os profissionais?
5. Qual e o indice de adocao de Inteligencia Artificial e seu impacto?
6. Existem diferencas relevantes entre regioes, senioridades ou modelos de trabalho?
7. Quais oportunidades e desafios podem ser identificados para empresas que desejam investir em Dados e IA?

---

**Fontes e referencias**

- Data Hackers — State of Data BR: https://www.kaggle.com/datahackers/datasets
- AWS Glue: https://docs.aws.amazon.com/glue/
