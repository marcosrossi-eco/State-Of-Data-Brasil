# Arquitetura da Solução — Tech Challenge State of Data Brasil

> **Projeto:** Engenharia de Dados & Analytics aplicada ao panorama do mercado brasileiro de Dados  
> **Fonte:** State of Data Brasil (Data Hackers x Bain) — 2023, 2024 e 2025-2026  
> **Público:** Instituição Financeira de grande porte que expande área de Dados, Analytics e IA

---

## 1. Visão Geral

A solução implementa o ciclo completo de **Big Data & Analytics** em ambiente cloud, simulado na AWS
(através do AWS Academy Lab), com foco em:

1. **Ingestão** — dados brutos da pesquisa no S3;
2. **Processamento distribuído** — Apache Spark via AWS Glue Jobs;
3. **Armazenamento em camadas** — Bronze / Silver / Gold;
4. **Catalogação** — AWS Glue Data Catalog;
5. **Consulta analítica** — AWS Athena / Glue Notebook / Spark SQL;
6. **Visualização** — gráficos (Matplotlib / Seaborn) e material executivo.

O fluxo lógico completo é:

```
S3 (raw) --> Glue Job (Spark) --> S3 (bronze) --> Glue Data Catalog
                                                    |
                                                    v
                                              Glue Job (Spark) --> S3 (silver) --> Glue Data Catalog
                                                    |
                                                    v
                                              Glue Job (Spark) --> S3 (gold)  --> Athena / Glue Notebook
                                                    |
                                                    v
                                    Consultas analiticas (Spark SQL / Pandas) --> Graficos
```

---

## 2. Arquitetura AWS (componentes e responsabilidades)

### 2.1. Amazon S3 (Data Lake)

| Prefixo / Pasta | Conteúdo | Camada |
|---|---|---|
| `s3://tech-challenger-datalake/raw/state-of-data/` | CSVs originais das pesquisas (2023, 2024, 2025-2026) | Raw |
| `s3://tech-challenger-datalake/bronze/state-of-data/state_of_data_<ano>/` | Parquet com o esquema original | Bronze |
| `s3://tech-challenger-datalake/silver/state-of-data/state_of_data_<ano>/` | Parquet com dados tratados | Silver |
| `s3://tech-challenger-datalake/gold/state-of-data/` | Tabelas analiticas agregadas (Parquet) | Gold |

### 2.2. AWS Glue

| Serviço / Recurso | Responsabilidade |
|---|---|
| **AWS Glue Jobs** (Spark) | Execução dos jobs de ingestão (`glue_job_bronze`), limpeza (`glue_job_silver`) e agregação (`glue_job_gold`) |
| **AWS Glue Notebooks** | Ambiente de análise/interatividade (notebooks `01` a `04`) |
| **AWS Glue Data Catalog** | Registro das tabelas nos bancos `data_analytics.bronze`, `data_analytics.silver` e `data_analytics.gold` |
| **AWS Glue Studio** | Orquestracao visual do pipeline |

### 2.3. Amazon Athena

- Consome as tabelas registradas no Glue Data Catalog (camadas Bronze/Silver/Gold);
- Permite consultas ad-hoc via SQL (Trino/Presto on Spark) para validação e consumo.

### 2.4. Amazon S3 + IAM + CloudWatch

- Bucket dedicado ao projeto (`tech-challenger-datalake`);
- IAM Role com permissões de leitura/escrita no bucket e no Glue Data Catalog;
- CloudWatch para logs/métricas dos Glue Jobs.

---

## 3. Fluxo Detalhado do Pipeline

### 3.1. Ingestão (Bronze)

1. **Origem:** `s3a://tech-challenger-datalake/raw/state-of-data/State of Data <ano>.csv`  
   (em execução local: `file:///Users/user/Desktop/H de dados/State of Data <ano>.csv`).
2. **Trigger:** AWS Glue Job `glue_job_bronze` (ou notebook `01_bronze_ingestion`).
3. **Processamento:** `spark.read.format("csv").option("header", "true").option("all_varchar", "true")`.
4. **Destino:** `s3a://tech-challenger-datalake/bronze/state-of-data/state_of_data_<ano>/` em Parquet.
5. **Catalogação:** `data_analytics.bronze.state_of_data_<ano>`.
6. **Regra:** nenhuma transformação — schema bruto preservado.

### 3.2. Transformação e Qualidade (Silver)

1. **Origem:** tabela Bronze catalogada (`data_analytics.bronze.state_of_data_<ano>`).
2. **Processamento (scripts/silver.py):**
   - `TRIM` em todas as colunas (respostas recebidas com espaços acidentais);
   - normalização de colunas logicas (`TRUE/FALSE/SIM/NAO/1/0`);
   - flags de times de dados normalizadas (`analytics_engineer`, `engenharia_dados`, ...);
   - dedup por `0.a_token`;
   - metadado `survey_year`.
3. **Destino:** `s3a://tech-challenger-datalake/silver/state-of-data/state_of_data_<ano>/` em Parquet.
4. **Catalogação:** `data_analytics.silver.state_of_data_<ano>`.

### 3.3. Modelagem Analítica (Gold)

1. **Origem:** tabela Silver catalogada.
2. **Processamento (scripts/gold.py) — via Spark SQL (`CREATE TABLE ... AS SELECT`):**
   - `tb_mercado_<ano>` — estrutura do mercado (times de dados, headcount);
   - `tb_diversidade_genero_<ano>` — distribuição por genero;
   - `tb_adocao_tec_<ano>` — adoção de tecnologias (linguagens, bancos, cloud, BI, ETL);
   - `tb_adocao_ia_<ano>` — indice de adoção de IA e impacto;
   - `tb_diferencas_<ano>` — diferenças por região / senioridade / modelo de trabalho.
3. **Destino:** `s3a://tech-challenger-datalake/gold/state-of-data/tb_<dominio>_<ano>/` (tabelas no Glue Data Catalog, DB `data_analytics.gold`).

### 3.4. Consulta e Consumo

1. **Analitistas / Athena:** `SELECT ... FROM data_analytics.gold.tb_...`.
2. **Notebooks:** Glue Notebook consulta as tabelas Gold e materializa gráficos.
3. **Consumidores finais:** S3 Gold → Athena / Glue / qualquer ferramenta (PowerBI/ Looker Studio) ou exportação CSV.

---

## 4. Desenho no Draw.io (sugestão de layout)

Para facilitar o desenho no **Draw.io**, sugere-se o seguinte desenho lógico:

```
[1. S3 - Raw]                [2. Glue Job Bronze]      [3. S3 - Bronze]
data_analytics/raw           (spark.read.csv)           (Parquet overwrite)
State of Data <ano>.csv  ────────────────►  ────────────────►  s3://.../bronze/state_of_data_<ano>/

[4. Glue Data Catalog] <──────────────────────────────────────────────────┐
                                │                                                │
                                ▼                                                │
[5. Glue Job Silver]  ──(read parquet)──► [6. S3 - Silver]  ──► [7. Glue Catalog]   │
                                                     (silver/state_of_data_<ano>)          │
                                                                                     │
                                                                                     │
[8. Glue Job Gold]   ──(read silver)─► [9. S3 - Gold]   ──► [10. Glue Catalog Gold]
                                                     (gold/tb_*)                     (gold/tb_*)

[11. Athena / Glue Notebook] <── tabela Gold (SQL) ───────────────────────────┘
        │
        ▼
[12. Insights / Graficos] --> outputs/*.png --> Material executivo
```

**Sugestão de blocos no Draw.io:**

1. **Source / Ingestão:** S3 Raw (`State of Data 2023/2024/2025-2026.csv`), seta para Glue Job Bronze.
2. **Camada Bronze:** S3 Bronze (`state_of_data_<ano>`), Glue Data Catalog (tabelas `bronze.*`).
3. **Camada Silver:** Glue Job Silver → S3 Silver → Glue Data Catalog (`silver.*`).
4. **Camada Gold:** Glue Job Gold → S3 Gold → Glue Data Catalog (`gold.*`).
5. **Consumo:** Athena + Glue Notebook → gráficos.

Cores sugeridas: Raw (cinza), Bronze (laranja), Silver (amarelo), Gold (verde), Jobs/Catalogo (azul).

---

## 5. Tabela de rô / responsabilidade

| Componente | Responsabilidade | Artefato |
|---|---|---|
| `scripts/bronze.py` | Ingestão + gravação Bronze | Glue Job Bronze / Notebook 01 |
| `scripts/silver.py` | Limpeza, nulos, tipos, dedup | Glue Job Silver / Notebook 02 |
| `scripts/gold.py` | Agregações via Spark SQL | Glue Job Gold / Notebook 03 |
| `notebooks/04_insights_visao_geral.ipynb` | Métricas + gráficos | Matplotlib / Seaborn |
| `sql/*.sql` | Consultas analíticas prontas | Athena / Glue |

---

## 6. Próximos passos

- [ ] Criar bucket S3 dedicado e IAM Role no AWS Academy Lab;
- [ ] Criar Glue Jobs (3) a partir dos scripts em `glue_jobs/`;
- [ ] Criar Glue Database `data_analytics` e tabelas no Data Catalog;
- [ ] Criar endpoints no Athena;
- [ ] Desenhar o diagrama no Draw.io (seguindo a seção 4);
- [ ] Gerar material executivo (PPT/PDF) com gráficos;
- [ ] Registrar telas de validação no Athena.

---

**Referências:**  
- Kaggle Data Hackers — State of Data: https://www.kaggle.com/datahackers/datasets  
- AWS Glue Documentation: https://docs.aws.amazon.com/glue/
