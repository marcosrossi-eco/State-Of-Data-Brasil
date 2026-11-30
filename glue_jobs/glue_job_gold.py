# -*- coding: utf-8 -*-
"""AWS Glue Job - Camada Gold | Tech Challenge State of Data Brasil.

Criacao das tabelas analiticas agregadas (Gold) via Spark SQL.

Job parameters:
    SURVEY_YEAR    -> ano da pesquisa (int). Ex.: 2025
    SURVEY_LABEL   -> rotulo do ano de pesquisa usado nas tabelas Gold. Ex.: 2025
"""

import os
import sys

sys.path.insert(0, "/Users/user/tech-challenge-state-of-data")

from scripts.gold import build_gold  # noqa: E402


def main() -> None:
    year = int(os.environ.get("SURVEY_YEAR", "2025"))
    survey_year_label = os.environ.get("SURVEY_LABEL", str(year))
    build_gold(year, survey_year_label)
    print(f"[GOLD] Agregacoes Gold concluidas. Ano: {year}")


if __name__ == "__main__":
    main()
