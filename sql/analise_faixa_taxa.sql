SELECT
    CASE
        WHEN diferenca_taxa <= 0 THEN 'Sem aumento'
        WHEN diferenca_taxa <= 0.25 THEN 'Ate 0.25'
        WHEN diferenca_taxa <= 0.50 THEN 'De 0.26 a 0.50'
        ELSE 'Acima de 0.50'
    END AS faixa_taxa,
    COUNT(*) AS total_simulacoes,
    SUM(CASE WHEN status = 'Desistiu' THEN 1 ELSE 0 END) AS desistencias,
    ROUND(
        AVG(CASE WHEN status = 'Desistiu' THEN 1.0 ELSE 0.0 END) * 100,
        2
    ) AS percentual_desistencia
FROM simulacoes_credito
GROUP BY faixa_taxa
ORDER BY percentual_desistencia DESC;