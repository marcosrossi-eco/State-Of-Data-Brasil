# -*- coding: utf-8 -*-
"""AWS Glue Job - Camada Silver | Tech Challenge State of Data Brasil.

Limpeza, tratamento de nulos, padronizacao de tipos e catalogacao da tabela.

Job parameters:
    SURVEY_YEAR  -> ano da pesquisa (int). Ex.: 2025
"""

import os
import sys

sys.path.insert(0, "/Users/user/tech-challenge-state-of-data")

from scripts.silver import clean, write_silver  # noqa: E402
from scripts.spark_session import spark  # noqa: E402


def main() -> None:
    year = int(os.environ.get("SURVEY_YEAR", "2025"))
    df = spark.read.format("parquet").load(f"s3a://tech-challenger-datalake/bronze/state-of-data/state_of_data_{year}")
    df_clean = clean(year, df)
    write_silver(year, df_clean)
    print(f"[SILVER] Limpeza concluida. Ano: {year}. Rows: {df_clean.count()}")


if __name__ == "__main__":
    main()
