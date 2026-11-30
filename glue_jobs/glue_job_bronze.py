# -*- coding: utf-8 -*-
"""AWS Glue Job - Camada Bronze | Tech Challenge State of Data Brasil.

Ingestao dos dados brutos (CSV) da pesquisa State of Data para o S3 (Parquet)
e registro da tabela no Glue Data Catalog.

Job parameters:
    SURVEY_YEAR  -> ano da pesquisa (int). Ex.: 2025
"""

import os
import sys

sys.path.insert(0, "/Users/user/tech-challenge-state-of-data")

from scripts.bronze import ingest, register_bronze_table  # noqa: E402


def main() -> None:
    year = int(os.environ.get("SURVEY_YEAR", "2025"))
    df = ingest(year)
    register_bronze_table(year)
    print(f"[GOLD/BRONZE] Ingestao concluida. Ano: {year}. Rows: {df.count()}")


if __name__ == "__main__":
    main()
