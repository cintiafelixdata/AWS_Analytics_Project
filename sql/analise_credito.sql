SELECT
    status,
    ROUND(AVG(diferenca_taxa), 2) AS media_diferenca_taxa,
    COUNT(*) AS quantidade
FROM simulacoes_credito
GROUP BY status;
