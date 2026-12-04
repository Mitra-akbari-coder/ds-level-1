USE sale

SELECT 
    mer.TERMINAL_NO,
    mer.SHOPNAME
FROM tb_merchants mer
LEFT JOIN tb_transactions tr
    ON mer.TERMINAL_NO = tr.TERMINALNO
GROUP BY mer.TERMINAL_NO, mer.SHOPNAME
HAVING 
    COUNT(tr.TERMINALNO) = 0
    OR SUM(tr.AMOUNT) = 0

