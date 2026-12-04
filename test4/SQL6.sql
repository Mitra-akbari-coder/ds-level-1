USE sale

SELECT 
    TRANDATE,
    TERMINALNO,
    COUNT(*) AS transaction_count,
    MAX(AMOUNT) AS max_amount
FROM tb_transactions
GROUP BY TRANDATE, TERMINALNO