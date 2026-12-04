USE sale

SELECT
    mer.PROVINCENAME,
    SUM(tr.AMOUNT) AS total_amount
FROM tb_transactions tr
INNER JOIN tb_merchants mer
    ON tr.TERMINALNO = mer.TERMINAL_NO
WHERE mer.PROVINCENAME IN (N'البرز', N'خوزستان')
    AND tr.TRANDATE BETWEEN '14011101' AND '14011130'
GROUP BY mer.PROVINCENAME