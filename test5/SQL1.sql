
USE sale

SELECT
    AVG(tr.AMOUNT) AS avg_transaction_amount,  -- میانگین هر شهر
    mer.CITYNAME,
    COUNT(*) AS transaction_count,
    AVG(tr.AMOUNT) AS avg_amount
FROM tb_transactions tr
INNER JOIN tb_merchants mer
    ON tr.TERMINALNO = mer.TERMINAL_NO
GROUP BY mer.CITYNAME
HAVING AVG(tr.AMOUNT) >     -- میانگین هر شهر
(
    SELECT AVG(AMOUNT)   -- میانگین کل
    FROM tb_transactions
)
ORDER BY avg_transaction_amount

