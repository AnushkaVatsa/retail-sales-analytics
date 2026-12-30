from pathlib import Path
import json, sqlite3
import pandas as pd
root=Path(__file__).resolve().parents[1]
k=json.loads((root/'outputs/kpis.json').read_text())['kpis']
df=pd.read_csv(root/'data/cleaned_sales.csv')
assert df.line_id.is_unique and df.status.eq('Completed').all()
assert df.region.notna().all()
assert abs(df.net_sales.sum()-k['revenue'])<0.01
assert abs(df.profit.sum()-k['profit'])<0.01
assert df.order_id.nunique()==k['orders']
assert df.quantity.sum()==k['units']
with sqlite3.connect(root/'outputs/retail.db') as con:
    stmts=[s.strip() for s in (root/'sql/analysis.sql').read_text().split(';') if s.strip()]
    results=[con.execute(s).fetchall() for s in stmts]
    assert results[0][0]==(k['revenue'],k['profit'],k['orders'],k['units'],k['margin'])
    assert abs(sum(row[1] for row in results[1])-k['revenue'])<.01
assert '__DATA__' not in (root/'outputs/dashboard.html').read_text()
print('PASS: line integrity, KPI reconciliation, SQL execution, dashboard data embedding.')
