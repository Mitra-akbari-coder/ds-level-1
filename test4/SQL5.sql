USE sale

SELECT 
    tr.TERMINALNO,
    SUM(tr.AMOUNT) AS totalamount,
    COUNT(*) AS transaction_count
FROM tb_transactions tr
WHERE tr.TRANDATE BETWEEN '14011101' AND '14011130'
GROUP BY tr.TERMINALNO
ORDER BY totalamount DESC