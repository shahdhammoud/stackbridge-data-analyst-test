-- Task 1: Applicants
SELECT
    id,
    scores,
    RANK() OVER (ORDER BY scores DESC) AS position
FROM examination;

-- Task 2: FULL JOIN
-- minimum 30 and maximum 50 rows

-- Task 3: Purchases
SELECT a.client_id
FROM account a
JOIN transaction t ON a.id = t.account_id
WHERE t.transaction_date >= CURRENT_DATE - INTERVAL '1 month'
AND t.type = 'buy'
GROUP BY a.client_id
HAVING SUM(t.amount) < 5000;
