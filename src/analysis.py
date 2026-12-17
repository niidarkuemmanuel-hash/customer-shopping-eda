"""Reproducible cleaning and descriptive metrics for a simulated retail dataset."""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {'Groceries','Fashion','Electronics','Home & Living','Beauty'}
CHANNELS = {'Online','In-store','Unknown'}
REQUIRED = ['transaction_id','customer_id','date','category','channel','quantity','unit_price_ghs','discount_rate']

def clean(raw):
    missing = set(REQUIRED)-set(raw.columns)
    if missing: raise ValueError(f'Missing columns: {sorted(missing)}')
    df = raw[REQUIRED].copy().drop_duplicates()
    if df.transaction_id.duplicated().any(): raise ValueError('Conflicting transaction IDs')
    df['date'] = pd.to_datetime(df.date,errors='coerce')
    for col in ['quantity','unit_price_ghs','discount_rate']:
        df[col] = pd.to_numeric(df[col],errors='coerce')
    df['channel'] = df.channel.fillna('Unknown')
    valid = (df.transaction_id.notna() & df.customer_id.notna() & df.date.between('2025-01-01','2025-12-31') &
             df.category.isin(CATEGORIES) & df.channel.isin(CHANNELS) &
             np.isfinite(df.quantity) & (df.quantity>0) & (df.quantity%1==0) &
             np.isfinite(df.unit_price_ghs) & (df.unit_price_ghs>0) & df.discount_rate.between(0,1))
    clean_df = df.loc[valid].copy()
    clean_df['net_sales_ghs'] = (clean_df.quantity * clean_df.unit_price_ghs * (1-clean_df.discount_rate)).round(2)
    clean_df['month'] = clean_df.date.dt.to_period('M').astype(str)
    audit = {'raw_rows':len(raw),'duplicates_removed':len(raw)-len(df),'invalid_rows_removed':int((~valid).sum()),
             'retained_rows':len(clean_df),'unknown_channel_retained':int(clean_df.channel.eq('Unknown').sum())}
    assert audit['raw_rows']==audit['duplicates_removed']+audit['invalid_rows_removed']+audit['retained_rows']
    return clean_df,audit

def summarize(df):
    if df.empty: raise ValueError('No valid transactions')
    cat = df.groupby('category').agg(transactions=('transaction_id','size'),net_sales_ghs=('net_sales_ghs','sum')).sort_values('net_sales_ghs',ascending=False)
    cat['share_pct']=100*cat.net_sales_ghs/cat.net_sales_ghs.sum()
    monthly = df.groupby('month').agg(transactions=('transaction_id','size'),net_sales_ghs=('net_sales_ghs','sum')).reindex(pd.period_range('2025-01','2025-12',freq='M').astype(str),fill_value=0)
    channels = df.groupby('channel').agg(transactions=('transaction_id','size'),net_sales_ghs=('net_sales_ghs','sum'),avg_order_ghs=('net_sales_ghs','mean'))
    customers=df.groupby('customer_id').size()
    disc=df.assign(discounted=np.where(df.discount_rate>0,'Discounted','Full price')).groupby('discounted').agg(transactions=('transaction_id','size'),avg_order_ghs=('net_sales_ghs','mean'),net_sales_ghs=('net_sales_ghs','sum'))
    stats={'transactions':len(df),'customers':int(customers.size),'net_sales_ghs':round(float(df.net_sales_ghs.sum()),2),
           'avg_order_ghs':round(float(df.net_sales_ghs.mean()),2),'repeat_customer_pct':round(float((customers>1).mean()*100),2),
           'median_order_ghs':round(float(df.net_sales_ghs.median()),2)}
    assert np.isclose(cat.net_sales_ghs.sum(),stats['net_sales_ghs'])
    assert np.isclose(monthly.net_sales_ghs.sum(),stats['net_sales_ghs'])
    assert np.isclose(channels.net_sales_ghs.sum(),stats['net_sales_ghs'])
    return stats,cat,monthly,channels,disc

if __name__ == '__main__':
    import json
    df,audit=clean(pd.read_csv(ROOT/'data/shopping_transactions.csv'))
    stats,cat,monthly,channels,disc=summarize(df)
    dest=ROOT/'outputs'; dest.mkdir(exist_ok=True)
    (dest/'metrics.json').write_text(json.dumps({'audit':audit,'kpis':stats},indent=2)+'\n')
    for name,table in [('category',cat),('monthly',monthly),('channel',channels),('discount',disc)]:
        table.to_csv(dest/f'{name}.csv')
    print(json.dumps({'audit':audit,'kpis':stats},indent=2))
    print(cat.round(2)); print(monthly.round(2)); print(channels.round(2));print(disc.round(2))
