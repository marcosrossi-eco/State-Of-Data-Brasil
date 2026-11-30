-- ============================================================================
-- 07 - Quais oportunidades e desafios podem ser identificados para empresas
-- que desejam investir em Dados e Inteligencia Artificial?
-- Pergunta de negocio: Oportunidades e desafios de mercado
-- Fonte: Silver - data_analytics.silver.state_of_data_<ano> (pergunta 3.d / 5)
-- ============================================================================
-- Principais desafios relatados pelos gestores de times de dados
SELECT
    TRIM(`3.d_desafios_como_gestor`) AS desafio,
    COUNT(*) AS total_respondentes
FROM data_analytics.silver.state_of_data_2025
WHERE `3.d_desafios_como_gestor` IS NOT NULL
  AND TRIM(`3.d_desafios_como_gestor`) <> ''
GROUP BY desafio
ORDER BY total_respondentes DESC;

-- Objetivos e oportunidades de carreira na area de dados (pergunta 5)
SELECT
    TRIM(`5.a_objetivo_na_area_de_dados`) AS objetivo,
    COUNT(*) AS total_respondentes
FROM data_analytics.silver.state_of_data_2025
WHERE `5.a_objetivo_na_area_de_dados` IS NOT NULL
  AND TRIM(`5.a_objetivo_na_area_de_dados`) <> ''
GROUP BY objetivo
ORDER BY total_respondentes DESC;

-- Para Athena:
-- USE database silver;
-- SELECT TRIM(\`3.d_desafios_como_gestor\`) AS desafio, COUNT(*) AS total_respondentes
-- FROM state_of_data_2025
-- WHERE \`3.d_desafios_como_gestor\` IS NOT NULL AND TRIM(\`3.d_desafios_como_gestor\`) <> ''
-- GROUP BY desafio ORDER BY total_respondentes DESC;
