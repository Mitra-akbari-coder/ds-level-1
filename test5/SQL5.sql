USE sale

SELECT
    mer.TERMINAL_NO,

    COUNT(tr.TERMINALNO) AS TOTAL_TRANSACTIONS,

    SUM(
        CASE
            WHEN tr.TRANTYPE = '00' THEN 1
            ELSE 0
        END
    ) AS PURCHASE_COUNT,

    SUM(
        CASE
            WHEN tr.TRANTYPE = '31' THEN 1
            ELSE 0
        END
    ) AS REMAIN_COUNT,

    SUM(
        CASE
            WHEN tr.TRANTYPE = '50' THEN 1
            ELSE 0
        END
    ) AS TOPUP_COUNT,

    ISNULL(SUM(tr.AMOUNT),0) AS TOTAL_AMOUNT

FROM tb_merchants mer

LEFT JOIN tb_transactions tr
    ON mer.TERMINAL_NO = tr.TERMINALNO
    AND tr.TRANDATE BETWEEN '14011001' AND '14011030'

GROUP BY mer.TERMINAL_NO

ORDER BY mer.TERMINAL_NO
