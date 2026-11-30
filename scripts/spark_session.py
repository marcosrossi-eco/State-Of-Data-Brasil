"""
SparkSession utilitária para o Tech Challenge - State of Data Brasil.

Em ambiente AWS (Glue Job / AWS Academy Lab) cria a SparkSession com as
configurações padrão do Glue (yarn, warehouse local, S3 via IAM role).
Em ambiente local cria uma sessão local para desenvolvimento.
"""

import os

from pyspark.sql import SparkSession


def is_running_on_glue() -> bool:
    """Detecta execução dentro de um AWS Glue Job."""
    return bool(os.environ.get("GLUE_JOB_NAME")) or bool(os.environ.get("AWS_GLUE_JOB_NAME"))


def get_spark(app_name: str = "TechChallenge-StateOfData"):
    """Retorna uma SparkSession configurada para AWS Glue ou local."""
    if is_running_on_glue():
        spark = (
            SparkSession.builder
            .appName(app_name)
            .master("yarn")
            .config("spark.sql.shuffle.partitions", "auto")
            .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
            .config("spark.hadoop.fs.s3a.aws.credentials.provider", "com.amazonaws.auth.iam.IamCredentialsProvider")
            .getOrCreate()
        )
    else:
        spark = (
            SparkSession.builder
            .appName(app_name)
            .master("local[2]")
            .config("spark.sql.shuffle.partitions", "4")
            .config("spark.ui.enabled", "false")
            .getOrCreate()
        )

    return spark


# Instância padrão reutilizada pelos módulos de pipeline
spark = get_spark("TechChallenge-StateOfData")
