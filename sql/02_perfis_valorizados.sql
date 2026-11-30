-- ============================================================================
-- 02 - Quais perfis profissionais sao mais valorizados pelo mercado?
-- Pergunta de negocio: Perfis profissionais / perfis valorizados
-- Fonte: Gold - data_analytics.gold.tb_mercado_<ano> (composicao de times de dados)
-- ============================================================================
SELECT
    survey_year,
    total_analytics_engineer,
    total_engenharia_dados,
    total_analista_dados,
    total_cientista_dados,
    total_dba,
    total_analista_bi,
    total_arquiteto_dados,
    total_data_product_manager,
    total_business_analyst,
    total_ml_engineer_ai
FROM data_analytics.gold.tb_mercado_2025
ORDER BY survey_year DESC;

-- Para Athena:
-- USE database gold;
-- SELECT survey_year, total_analytics_engineer, total_analista_dados
-- FROM tb_mercado_2025 ORDER BY survey_year DESC;
