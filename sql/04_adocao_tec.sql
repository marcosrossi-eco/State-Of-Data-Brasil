-- ============================================================================
-- 04 - Quais tecnologias apresentam maior adocao entre os profissionais?
-- Pergunta de negocio: Adocao de tecnologias / stack
-- Fonte: Gold - data_analytics.gold.tb_adocao_tec_<ano>
-- ============================================================================
SELECT *
FROM data_analytics.gold.tb_adocao_tec_2025
ORDER BY survey_year DESC, tecnologia;

-- Para Athena:
-- USE database gold;
-- SELECT * FROM tb_adocao_tec_2025 ORDER BY survey_year DESC, tecnologia;
