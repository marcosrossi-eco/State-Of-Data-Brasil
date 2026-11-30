-- ============================================================================
-- 01 - Como esta estruturado o mercado brasileiro de Dados?
-- Pergunta de negocio: Estrutura do mercado / panorama geral
-- Fonte: Gold - data_analytics.gold.tb_mercado_<ano>
-- ============================================================================
SELECT *
FROM data_analytics.gold.tb_mercado_2025
ORDER BY survey_year DESC;

-- Variante para Athena (catalogo Glue): conectar ao catalogo e consultar
-- USE database gold;
-- SELECT * FROM tb_mercado_2025 ORDER BY survey_year DESC;
