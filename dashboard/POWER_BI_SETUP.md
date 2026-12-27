# Power BI setup
1. Open Power BI Desktop > Get Data > Text/CSV > data/processed/cleaned_credit_data.csv.
2. Rename table Customers. Verify numeric fields and text categories; keep blank age as null.
3. Create each measure from measures.dax separately using New measure. Format High Risk Percentage as percentage.
4. Overview page: cards for total customers, poor-score percentage, average income and total debt; donut by Credit_Score with Total Customers.
5. Customer page: bar chart Age_Group vs Total Customers, Occupation vs Total Customers, Credit_Score vs Average Income.
6. Risk page: Credit_Score vs Average Debt and Average Delays; scatter debt vs utilization with Customer_ID as detail.
7. Add slicers for occupation, age group and score. Use navy background accents and green/amber/red score colors.
8. Save as credit_risk_dashboard.pbix. This native file is not included in the ZIP.