"""Generate a synthetic retail dataset (with deliberate data-quality issues) for practice."""
import random, csv
from datetime import date, timedelta
random.seed(7)

geo = {
 "West":  {"Maharashtra":["Mumbai","Pune","Nagpur"], "Gujarat":["Ahmedabad","Surat"]},
 "North": {"Delhi":["New Delhi"], "Punjab":["Ludhiana","Amritsar"], "Uttar Pradesh":["Lucknow","Noida"]},
 "South": {"Karnataka":["Bengaluru","Mysuru"], "Tamil Nadu":["Chennai","Coimbatore"], "Kerala":["Kochi"]},
 "East":  {"West Bengal":["Kolkata","Siliguri"], "Odisha":["Bhubaneswar"]},
}
region_w = {"West":0.34,"North":0.26,"South":0.28,"East":0.12}
catalog = {
 "Technology":      {"Phones":(8000,60000,0.16),"Laptops":(35000,90000,0.12),"Accessories":(500,6000,0.24)},
 "Furniture":       {"Chairs":(3000,18000,0.14),"Tables":(6000,30000,-0.02),"Bookcases":(4000,20000,0.01)},
 "Office Supplies": {"Paper":(100,1500,0.30),"Binders":(150,2500,0.22),"Storage":(500,6000,0.12)},
}
segments = ["Consumer","Corporate","Home Office"]
seg_w = [0.52,0.31,0.17]
ship = ["Standard Class","Second Class","First Class","Same Day"]
names1 = ["Aarav","Vivaan","Aditya","Ananya","Diya","Isha","Rohan","Kabir","Meera","Neha","Priya","Rahul","Sanjay","Tara","Uma","Vikram","Zoya","Kavya","Arjun","Nikhil"]
names2 = ["Sharma","Patil","Iyer","Reddy","Das","Mehta","Khan","Singh","Nair","Gupta","Joshi","Verma"]

customers=[]
for i in range(1,181):
    seg = random.choices(segments, seg_w)[0]
    reg = random.choices(list(region_w), list(region_w.values()))[0]
    st = random.choice(list(geo[reg])); city = random.choice(geo[reg][st])
    customers.append((f"CUST-{1000+i}", f"{random.choice(names1)} {random.choice(names2)}", seg, reg, st, city))
# heavy buyers: weights follow a skewed distribution
cw = [min(random.paretovariate(1.6),12) for _ in customers]

rows=[]
d0 = date(2024,1,1)
for oid in range(1,1201):
    c = random.choices(customers, cw)[0]
    cat = random.choice(list(catalog)); sub = random.choice(list(catalog[cat]))
    lo,hi,mg = catalog[cat][sub]
    # seasonality: more orders in Oct-Dec
    while True:
        od = d0 + timedelta(days=random.randint(0,729))
        if random.random() < (1.0 if od.month in (10,11,12) else 0.65): break
    qty = random.randint(1,6)
    disc = random.choices([0,0.05,0.10,0.20,0.30,0.40],[40,15,15,15,10,5])[0]
    price = random.randint(lo,hi)
    sales = round(price*qty*(1-disc))
    profit = round(sales*(mg - disc*0.5 + random.uniform(-0.04,0.04)))
    sd = od + timedelta(days=random.randint(1,7))
    rows.append([f"ORD-{20000+oid}", od.isoformat(), sd.isoformat(), random.choice(ship), c[0], c[1], c[2], "India", c[3], c[4], c[5], cat, sub, sales, qty, disc, profit])

# ---- inject data-quality problems (to be fixed in cleaning step) ----
for _ in range(15): rows.append(list(random.choice(rows)))                 # duplicates
for _ in range(12): rows[random.randrange(len(rows))][8] = rows[random.randrange(len(rows))][8].lower()  # inconsistent case
for _ in range(10): rows[random.randrange(len(rows))][13] = ""            # missing sales
for _ in range(8):  rows[random.randrange(len(rows))][6] = " Consumer "   # stray spaces
for _ in range(6):  r=rows[random.randrange(len(rows))]; r[1]=date.fromisoformat(r[1]).strftime("%d/%m/%Y")  # date format mix
random.shuffle(rows)

hdr=["Order ID","Order Date","Ship Date","Ship Mode","Customer ID","Customer Name","Segment","Country","Region","State","City","Category","Sub-Category","Sales","Quantity","Discount","Profit"]
with open("data/raw/retail_raw.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(hdr); w.writerows(rows)
print("raw rows:",len(rows))
