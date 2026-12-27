from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
rng=np.random.default_rng(42)
n=3000
age=rng.integers(18,66,n)
income=np.round(rng.lognormal(10.8,.55,n),2)
debt=np.round(income*rng.uniform(.01,.8,n),2)
delay=rng.poisson(5,n)
util=np.round(rng.uniform(5,95,n),2)
score=delay*.45+util/30+debt/income*3+rng.normal(0,1,n)
df=pd.DataFrame(dict(Customer_ID=[f'C{i:05}' for i in range(n)],Age=age,Occupation=rng.choice(['Engineer','Teacher','Manager','Other'],n),Annual_Income=income,Outstanding_Debt=debt,Num_of_Delayed_Payment=delay,Credit_Utilization_Ratio=util,Interest_Rate=rng.integers(5,30,n),Num_of_Loan=rng.integers(0,8,n),Credit_Score=np.select([score>7,score<4],['Poor','Good'],default='Standard')))
df['Annual_Income']=df['Annual_Income'].astype(str)
df.loc[0,'Annual_Income']='45000_'
df.loc[1,'Age']=-5
df.loc[2,'Occupation']=None
df=pd.concat([df,df.iloc[:10]],ignore_index=True)
(ROOT/'data/raw').mkdir(parents=True,exist_ok=True)
df.to_csv(ROOT/'data/raw/credit_data.csv',index=False)
