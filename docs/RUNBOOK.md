# Runbook de Execução — Tech Challenge State of Data Brasil

Checklist de próximos passos do item 5 do plano de entrega, com comandos e fluxo de execução.

## 0. Pré-requisitos

- AWS Academy Lab com assinatura ativa;
- AWS CLI configurado (`aws configure`);
- Boto3 instalado: `pip install boto3`;
- PySpark instalado: `pip install pyspark`.

## 1. Criar bucket S3 dedicado

```bash
aws s3api create-bucket --bucket tech-challenger-datalake --region us-east-1
```

## 2. Criar IAM Role (S3 + Glue)

```bash
aws iam create-role \
  --role-name GlueTechChallengeStateOfData \
  --assume-role-policy-document '{
    "Version": "2012-10-17",
    "Statement": [{
      "Effect": "Allow",
      "Principal": {"Service": "glue.amazonaws.com"},
      "Action": "sts:AssumeRole"
    }]
  }'

aws iam attach-role-policy \
  --role-name GlueTechChallengeStateOfData \
  --policy-arn arn:aws:iam::aws:policy/service-role/GlueServiceRole

aws iam put-role-policy \
  --role-name GlueTechChallengeStateOfData \
  --policy-name TechChallengeStateOfDataS3 \
  --policy-document '{
    "Version": "2012-10-17",
    "Statement": [
      {"Effect": "Allow", "Action": ["s3:GetObject","s3:PutObject","s3:DeleteObject"], "Resource": "arn:aws:s3:::tech-challenger-datalake/*"},
      {"Effect": "Allow", "Action": ["s3:ListBucket"], "Resource": "arn:aws:s3:::tech-challenger-datalake"}
    ]
  }'
```

## 3. Criar Glue Database e tabelas

```sql
CREATE DATABASE IF NOT EXISTS data_analytics;
CREATE TABLE IF NOT EXISTS data_analytics.bronze.state_of_data_2025
  USING PARQUET LOCATION 's3://tech-challenger-datalake/bronze/state-of-data/state_of_data_2025';
CREATE TABLE IF NOT EXISTS data_analytics.silver.state_of_data_2025
  USING PARQUET LOCATION 's3://tech-challenger-datalake/silver/state-of-data/state_of_data_2025';
CREATE TABLE IF NOT EXISTS data_analytics.gold.tb_mercado_2025
  USING PARQUET LOCATION 's3://tech-challenger-datalake/gold/state-of-data/tb_mercado_2025';
```

## 4. Criar Glue Jobs (ETL)

Dois caminhos:

**Via console:** AWS Glue Console → Jobs → Create job, usando o script de `glue_jobs/`, com:

- `glue_job_bronze.py`: `SURVEY_YEAR=2025`
- `glue_job_silver.py`: `SURVEY_YEAR=2025`
- `glue_job_gold.py`: `SURVEY_YEAR=2025`, `SURVEY_LABEL=2025`

**Via IaC (boto3):**

```python
import boto3

glue = boto3.client('glue')

for job_name, script, args in [
    ('glue-job-bronze', 'glue_job_bronze.py', {'SURVEY_YEAR': '2025'}),
    ('glue-job-silver', 'glue_job_silver.py', {'SURVEY_YEAR': '2025'}),
    ('glue-job-gold',   'glue_job_gold.py',   {'SURVEY_YEAR': '2025', 'SURVEY_LABEL': '2025'}),
]:
    glue.create_job(
        Name=job_name,
        Role='GlueTechChallengeStateOfData',
        Command={'Name': 'glue_python_shell', 'Role': 'GlueServiceRole', 'PythonVersion': '3.10', 'Script': {'S3Location': {'Bucket': 'tech-challenger-datalake', 'Key': f'jobs/{job_name}.py'}}},
        DefaultArguments={'Job': f'{"--table_prefix" if False else ""}': ''},
        ... # argumentos adicionais via --arguments
    )
```

## 5. Executar pipeline

```bash
aws glue start-job-run --job-name glue-job-bronze --arguments '{"SURVEY_YEAR": "2025"}'
aws glue start-job-run --job-name glue-job-silver --arguments '{"SURVEY_YEAR": "2025"}'
aws glue start-job-run --job-name glue-job-gold  --arguments '{"SURVEY_YEAR": "2025", "SURVEY_LABEL": "2025"}'
```

## 6. Athena

```sql
USE database gold;
SELECT * FROM tb_mercado_2025;
SELECT * FROM tb_adocao_tec_2025;
SELECT * FROM tb_adocao_ia_2025;
```

## 7. Gráficos

Executar `notebooks/04_insights_visao_geral.ipynb` (Glue Notebook ou Studio Code Editor) e salvar em `outputs/`.

## 8. Material executivo

Combinar gráficos (`outputs/*.png`) + storytelling (`docs/INDICADORES.md`) + arquitetura (`docs/ARQUITETURA.md`) em PPT/PDF.
