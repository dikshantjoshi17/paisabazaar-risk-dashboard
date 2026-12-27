CREATE DATABASE IF NOT EXISTS paisabazaar_db;
USE paisabazaar_db;
CREATE TABLE customers (
  Customer_ID VARCHAR(50) PRIMARY KEY,
  Age DOUBLE NULL,
  Occupation VARCHAR(50),
  Annual_Income DOUBLE NULL,
  Outstanding_Debt DOUBLE NULL,
  Num_of_Delayed_Payment DOUBLE NULL,
  Credit_Utilization_Ratio DOUBLE NULL,
  Interest_Rate DOUBLE NULL,
  Num_of_Loan DOUBLE NULL,
  Credit_Score VARCHAR(50),
  Age_Group VARCHAR(50),
  Credit_Risk VARCHAR(50),
  Debt_to_Income DOUBLE NULL,
  Utilization_Group VARCHAR(50)
);
-- Import cleaned CSV using MySQL Workbench Table Data Import Wizard into customers.