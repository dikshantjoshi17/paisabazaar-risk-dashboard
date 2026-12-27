USE paisabazaar_db;

-- Query 1
SELECT COUNT(*) AS customers FROM customers;

-- Query 2
SELECT Credit_Score, COUNT(*) AS customers FROM customers GROUP BY Credit_Score;

-- Query 3
SELECT AVG(Annual_Income) AS avg_income FROM customers;

-- Query 4
SELECT SUM(Outstanding_Debt) AS total_debt FROM customers;

-- Query 5
SELECT AVG(CASE WHEN Credit_Score='Poor' THEN 100.0 ELSE 0 END) AS poor_pct FROM customers;

-- Query 6
SELECT Credit_Score, AVG(Annual_Income) AS average_value FROM customers GROUP BY Credit_Score;

-- Query 7
SELECT Credit_Score, AVG(Outstanding_Debt) AS average_value FROM customers GROUP BY Credit_Score;

-- Query 8
SELECT Credit_Score, AVG(Num_of_Delayed_Payment) AS average_value FROM customers GROUP BY Credit_Score;

-- Query 9
SELECT Credit_Score, AVG(Credit_Utilization_Ratio) AS average_value FROM customers GROUP BY Credit_Score;

-- Query 10
SELECT Credit_Score, AVG(Interest_Rate) AS average_value FROM customers GROUP BY Credit_Score;

-- Query 11
SELECT Credit_Score, AVG(Num_of_Loan) AS average_value FROM customers GROUP BY Credit_Score;

-- Query 12
SELECT Credit_Score, AVG(Debt_to_Income) AS average_value FROM customers GROUP BY Credit_Score;

-- Query 13
SELECT Age_Group, COUNT(*) AS n, AVG(CASE WHEN Credit_Score='Poor' THEN 100.0 ELSE 0 END) AS poor_pct FROM customers GROUP BY Age_Group HAVING COUNT(*) >= 30 ORDER BY poor_pct DESC;

-- Query 14
SELECT Occupation, COUNT(*) AS n, AVG(CASE WHEN Credit_Score='Poor' THEN 100.0 ELSE 0 END) AS poor_pct FROM customers GROUP BY Occupation HAVING COUNT(*) >= 30 ORDER BY poor_pct DESC;

-- Query 15
SELECT Utilization_Group, COUNT(*) AS n, AVG(CASE WHEN Credit_Score='Poor' THEN 100.0 ELSE 0 END) AS poor_pct FROM customers GROUP BY Utilization_Group HAVING COUNT(*) >= 30 ORDER BY poor_pct DESC;

-- Query 16
WITH segments AS (SELECT Occupation, AVG(Outstanding_Debt) AS avg_debt FROM customers GROUP BY Occupation) SELECT *, DENSE_RANK() OVER (ORDER BY avg_debt DESC) AS debt_rank FROM segments;