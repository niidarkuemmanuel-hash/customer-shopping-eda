"""Generate fictional shopping transactions; no real customers or merchant data."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def generate(seed=42):
    rng = np.random.default_rng(seed)
    n = 3000
    categories = np.array(['Groceries','Fashion','Electronics','Home & Living','Beauty'])
    cat = rng.choice(categories, n, p=[.32,.23,.16,.15,.14])
    monthly = np.array([.065,.065,.073,.073,.075,.077,.077,.08,.08,.085,.115,.135])
    month = rng.choice(np.arange(1,13), n, p=monthly/monthly.sum())
    dates = pd.to_datetime([f'2025-{m:02d}-{rng.integers(1, pd.Period(f"2025-{m:02d}").days_in_month+1):02d}' for m in month])
    customer = rng.integers(1,701,n)
    base = pd.Series(cat).map({'Groceries':27,'Fashion':85,'Electronics':245,'Home & Living':110,'Beauty':49}).to_numpy()
    price = np.maximum(5,np.round(base*rng.lognormal(0,.38,n),2))
    quantity = rng.choice([1,2,3,4,5],n,p=[.52,.26,.13,.06,.03])
    channel = rng.choice(['Online','In-store'],n,p=[.46,.54]).astype(object)
    discount = rng.choice([0,.05,.10,.15,.20],n,p=[.50,.15,.18,.1,.07])
    df = pd.DataFrame({'transaction_id':[f'T{i:05d}' for i in range(1,n+1)],
                       'customer_id':[f'C{i:04d}' for i in customer], 'date':dates,
                       'category':cat,'channel':channel,'quantity':quantity,
                       'unit_price_ghs':price,'discount_rate':discount})
    df.loc[rng.choice(n,45,replace=False),'channel']=None
    df.loc[rng.choice(n,12,replace=False),'quantity']=0
    return pd.concat([df,df.sample(60,random_state=seed)],ignore_index=True).sample(frac=1,random_state=seed).reset_index(drop=True)

if __name__=='__main__':
    (ROOT/'data').mkdir(exist_ok=True)
    generate().to_csv(ROOT/'data/shopping_transactions.csv',index=False)
