import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
ROOT=Path.cwd()
if ROOT.name in ('notebooks','src'): ROOT=ROOT.parent
df=pd.read_csv(ROOT/'data/processed/cleaned_credit_data.csv')
(ROOT/'images').mkdir(exist_ok=True)
order=['Good','Standard','Poor']
for field,title,name in [('Credit_Score','Credit score distribution','credit_scores'),('Age_Group','Customers by age group','age_groups')]:
    ax=df[field].value_counts().plot.bar(title=title,rot=0)
    ax.set_ylabel('Customers'); plt.tight_layout(); plt.savefig(ROOT/f'images/{name}.png',dpi=150); plt.close()
for field,name in [('Annual_Income','income'),('Outstanding_Debt','debt'),('Num_of_Delayed_Payment','delays'),('Credit_Utilization_Ratio','utilization')]:
    ax=df.groupby('Credit_Score')[field].mean().reindex(order).plot.bar(title=f'Average {field} by score',rot=0)
    plt.tight_layout(); plt.savefig(ROOT/f'images/{name}.png',dpi=150); plt.close()
print(df.groupby('Credit_Score')[['Annual_Income','Outstanding_Debt','Num_of_Delayed_Payment','Credit_Utilization_Ratio']].mean())
