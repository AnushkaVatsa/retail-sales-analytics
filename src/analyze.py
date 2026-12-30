"""Clean retail data, compute reconciled KPIs, export SQL tables and dashboard data."""
from pathlib import Path
import json, sqlite3
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
raw=pd.read_csv(ROOT/'data/raw_orders.csv')
# Prefer the populated region on repeated line IDs; never deduplicate by order ID.
df=raw.assign(_known=raw.region.notna()).sort_values('_known',ascending=False,kind='stable').drop_duplicates('line_id').drop(columns='_known').copy()
missing=int(df.region.isna().sum()); df['region']=df.region.fillna('Unknown')
df['order_date']=pd.to_datetime(df.order_date,errors='raise'); df['month']=df.order_date.dt.strftime('%Y-%m')
assert df.line_id.is_unique and df.quantity.gt(0).all() and df.discount.between(0,1).all()
assert df.unit_price.gt(0).all() and df.unit_cost.ge(0).all()
cancelled=int(df.status.eq('Cancelled').sum()); sales=df[df.status.eq('Completed')].copy()
sales['gross_sales']=(sales.quantity*sales.unit_price).round(2)
sales['net_sales']=(sales.gross_sales*(1-sales.discount)).round(2)
sales['cost']=(sales.quantity*sales.unit_cost).round(2)
sales['profit']=(sales.net_sales-sales.cost).round(2)
sales['discount_band']=pd.cut(sales.discount,[-.001,.10,.25,1],labels=['0–10%','15–25%','30%+']).astype(str)
sales=sales.sort_values('line_id'); sales.to_csv(ROOT/'data/cleaned_sales.csv',index=False,date_format='%Y-%m-%d')
with sqlite3.connect(ROOT/'outputs/retail.db') as con: sales.to_sql('sales',con,if_exists='replace',index=False)

def summary(d):
    net=round(float(d.net_sales.sum()),2); profit=round(float(d.profit.sum()),2); orders=int(d.order_id.nunique())
    return dict(revenue=net,profit=profit,orders=orders,units=int(d.quantity.sum()),margin=round(100*profit/net,2) if net else 0,aov=round(net/orders,2) if orders else 0)

def aggregate(col):
    a=sales.groupby(col,observed=True).agg(revenue=('net_sales','sum'),profit=('profit','sum'),units=('quantity','sum'),orders=('order_id','nunique')).reset_index()
    a['margin_pct']=100*a.profit/a.revenue
    a=a.round(2); a.to_csv(ROOT/f'outputs/by_{col}.csv',index=False);return a

k=summary(sales); audit=dict(raw_rows=len(raw),duplicate_line_ids_removed=len(raw)-len(df),missing_region_retained=missing,cancelled_lines_excluded=cancelled,completed_lines=len(sales))
assert len(raw)==audit['duplicate_line_ids_removed']+cancelled+len(sales)
assert abs(k['revenue']-sales.gross_sales.sum()+((sales.gross_sales-sales.net_sales).sum()))<.01
for col in ['month','region','category','product','discount_band']: aggregate(col)
(ROOT/'outputs/kpis.json').write_text(json.dumps({'kpis':k,'audit':audit},indent=2))
# Compact line-level data for an offline, cross-filterable dashboard.
cols=['order_id','month','region','category','net_sales','profit','quantity']
payload=sales[cols].values.tolist()
template=(ROOT/'src/dashboard_template.html').read_text(); (ROOT/'outputs/dashboard.html').write_text(template.replace('__DATA__',json.dumps(payload,separators=(',',':'))))
print(json.dumps({'kpis':k,'audit':audit},indent=2))
