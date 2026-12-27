import pandas as pd
import numpy as np
from pathlib import Path
ROOT = Path.cwd()
if ROOT.name in ('notebooks','src'): ROOT=ROOT.parent
raw=pd.read_csv(ROOT/'data/raw/credit_data.csv')
df=raw.drop_duplicates().copy()
cols=['Age','Annual_Income','Outstanding_Debt','Num_of_Delayed_Payment','Credit_Utilization_Ratio','Interest_Rate','Num_of_Loan']
for c in cols:
    df[c]=pd.to_numeric(df[c].astype(str).str.replace('_','',regex=False),errors='coerce')
df.loc[~df.Age.between(18,100),'Age']=np.nan
df.loc[df.Annual_Income<=0,'Annual_Income']=np.nan
df.loc[df.Outstanding_Debt<0,'Outstanding_Debt']=np.nan
df.loc[~df.Credit_Utilization_Ratio.between(0,100),'Credit_Utilization_Ratio']=np.nan
df['Occupation']=df.Occupation.replace(['_______','_'],'Unknown').fillna('Unknown')
df=df[df.Credit_Score.isin(['Good','Standard','Poor']) & df.Customer_ID.notna()].copy()
assert df.Customer_ID.is_unique, 'Multiple records per customer: select latest dated record first.'
df['Age_Group']=pd.cut(df.Age,[17,25,35,45,100],labels=['18-25','26-35','36-45','46+']).astype('string').fillna('Unknown')
df['Credit_Risk']=df.Credit_Score.map({'Good':'Low','Standard':'Medium','Poor':'High'})
df['Debt_to_Income']=100*df.Outstanding_Debt/df.Annual_Income
df['Utilization_Group']=pd.cut(df.Credit_Utilization_Ratio,[-.01,30,60,100],labels=['Low','Medium','High'])
(ROOT/'data/processed').mkdir(parents=True,exist_ok=True)
df.to_csv(ROOT/'data/processed/cleaned_credit_data.csv',index=False)
print('Raw rows:',len(raw),'Clean rows:',len(df),'Missing values:',df.isna().sum().to_dict())
