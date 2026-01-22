-- Customer-level feature engineering using transactional data

SELECT
    CustomerID,

    -- Recency: days since last purchase
    DATEDIFF(
        '2011-12-10',
        MAX(InvoiceDate)
    ) AS recency_days,

    -- Frequency: number of unique purchases
    COUNT(DISTINCT InvoiceNo) AS frequency,

    -- Monetary: total customer spend
    SUM(Quantity * UnitPrice) AS monetary,

    -- Behavioral features
    COUNT(DISTINCT StockCode) AS product_diversity,
    AVG(Quantity * UnitPrice) AS avg_order_value

FROM online_retail
WHERE
    CustomerID IS NOT NULL
    AND Quantity > 0
    AND UnitPrice > 0

GROUP BY CustomerID;
