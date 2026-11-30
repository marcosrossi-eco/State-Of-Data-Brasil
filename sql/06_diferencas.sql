-- ============================================================================
-- 06 - Existem diferencas relevantes entre regioes, senioridades ou modelos
-- de trabalho?
-- Pergunta de negocio: Analises por segmento (regiao / senioridade / modelo)
-- Fonte: Gold - data_analytics.gold.tb_diferencas_<ano>
-- ============================================================================
SELECT *
FROM data_analytics.gold.tb_diferencas_2025
ORDER BY survey_year DESC, regiao, nivel, modelo_trabalho_atual;

-- Para Athena:
-- USE database gold;
-- SELECT * FROM tb_diferencas_2025 ORDER BY survey_year DESC, regiao, nivel, modelo_trabalho_atual;
