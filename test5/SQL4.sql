USE sale

SELECT
    tr.TERMINALNO,
    LEFT(tr.TRANDATE, 6) AS [MONTH],
    SUM(
        CASE
            WHEN tr.TRANTYPE = '50' AND tr.SERVICETYPE = 'PIN' AND tr.AMOUNT < 5000
                THEN 25

            WHEN tr.TRANTYPE = '50' AND tr.SERVICETYPE = 'PIN'
                 AND tr.AMOUNT BETWEEN 5000 AND 25000
                THEN tr.AMOUNT * 0.01

            WHEN tr.TRANTYPE = '50' AND tr.SERVICETYPE = 'PIN' AND tr.AMOUNT > 25000
                THEN 260

            WHEN tr.TRANTYPE = '31' AND tr.TRANSTATUS = 'REMAIN'
                THEN 200

            WHEN tr.SERVICETYPE = 'TopUP'
                THEN 100

            ELSE 0
        END
    ) AS TOTAL_FEE
FROM tb_transactions tr

GROUP BY
    tr.TERMINALNO,
    LEFT(tr.TRANDATE, 6)
ORDER BY
    tr.TERMINALNO,
    [MONTH]
