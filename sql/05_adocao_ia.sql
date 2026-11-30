-- ============================================================================
-- 05 - Qual e o indice de adocao de Inteligencia Artificial e seu impacto?
-- Pergunta de negocio: Adocao de IA / IA e impacto
-- Fonte: Gold - data_analytics.gold.tb_adocao_ia_<ano>
-- ============================================================================
SELECT *
FROM data_analytics.gold.tb_adocao_ia_2025
ORDER BY survey_year DESC;

-- Para Athena:
-- USE database gold;
-- SELECT * FROM tb_adocao_ia_2025 ORDER BY survey_year DESC;
