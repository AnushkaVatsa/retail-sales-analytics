"""Generate synthetic, reproducible retail orders; no real customer data."""
from pathlib import Path
import random, csv
from datetime import date,timedelta
ROOT=Path(__file__).resolve().parents[1]
r=random.Random(42)
products=[('Technology','Headphones',85,42),('Technology','Keyboard',65,31),('Technology','Monitor',230,145),('Furniture','Desk',320,235),('Furniture','Chair',175,119),('Furniture','Bookshelf',140,105),('Office Supplies','Notebook',12,5),('Office Supplies','Printer Paper',24,13),('Office Supplies','Desk Organizer',30,13)]
fields=['line_id','order_id','order_date','region','segment','category','product','quantity','unit_price','unit_cost','discount','status']
rows=[]
for n in range(1,2401):
    day=date(2025,1,1)+timedelta(days=r.randrange(365)); region=r.choices(['North','South','East','West'],[27,22,20,31])[0]; segment=r.choices(['Consumer','Corporate','Small Business'],[55,30,15])[0]
    status=r.choices(['Completed','Cancelled'],[96,4])[0]
    for j in range(r.choices([1,2,3],[55,35,10])[0]):
        category,product,price,cost=r.choice(products); qty=r.choices([1,2,3,4,5],[45,25,15,10,5])[0]
        discount=r.choices([0,.05,.10,.15,.20,.30,.40],[22,20,20,15,12,8,3])[0]
        rows.append(dict(zip(fields,[f'L{len(rows)+1:05}',f'O{n:05}',day.isoformat(),region,segment,category,product,qty,price,cost,discount,status])))
# Explicit duplicate records and missing region for cleaning practice.
for row in r.sample(rows,18): rows.append(row.copy())
for row in r.sample(rows[:len(rows)-18],12): row['region']=''
r.shuffle(rows)
with (ROOT/'data/raw_orders.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
print(f'Generated {len(rows)} raw records')
