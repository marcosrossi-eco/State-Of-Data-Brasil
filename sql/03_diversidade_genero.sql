-- ============================================================================
-- 03 - Qual e o cenario de diversidade de genero nas carreiras de dados?
-- Pergunta de negocio: Diversidade de genero
-- Fonte: Gold - data_analytics.gold.tb_diversidade_genero_<ano>
-- ============================================================================
SELECT *
FROM data_analytics.gold.tb_diversidade_genero_2025
ORDER BY survey_year DESC, genero;

-- Para Athena:
-- USE database gold;
-- SELECT * FROM tb_diversidade_genero_2025 ORDER BY survey_year DESC, genero;
