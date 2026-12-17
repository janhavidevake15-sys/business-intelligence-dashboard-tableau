"""Clean the raw CSV: remove duplicates, fix types/case/spaces, handle missing values, add derived fields."""
import pandas as pd
df = pd.read_csv("data/raw/retail_raw.csv")
log=[("Raw rows",len(df))]

n=len(df); df=df.drop_duplicates(); log.append(("Duplicate rows removed",n-len(df)))

for c in ["Segment","Region","State","City","Category","Sub-Category","Ship Mode","Customer Name"]:
    df[c]=df[c].astype(str).str.strip().str.title()
log.append(("Text columns trimmed + standardised case","done"))

def parse(s):
    for fmt in ("%Y-%m-%d","%d/%m/%Y"):
        try: return pd.to_datetime(s,format=fmt)
        except Exception: pass
    return pd.NaT
df["Order Date"]=df["Order Date"].map(parse); df["Ship Date"]=pd.to_datetime(df["Ship Date"])
log.append(("Unparseable dates",int(df["Order Date"].isna().sum())))

miss=int(df["Sales"].isna().sum()); df=df.dropna(subset=["Sales"]); log.append(("Rows dropped (missing Sales)",miss))

df["Year"]=df["Order Date"].dt.year; df["Month"]=df["Order Date"].dt.month
df["Month Name"]=df["Order Date"].dt.strftime("%b"); df["Quarter"]="Q"+df["Order Date"].dt.quarter.astype(str)
df["Profit Margin %"]=(df["Profit"]/df["Sales"]*100).round(2)
df["Ship Days"]=(df["Ship Date"]-df["Order Date"]).dt.days
df["Order Date"]=df["Order Date"].dt.strftime("%Y-%m-%d"); df["Ship Date"]=df["Ship Date"].dt.strftime("%Y-%m-%d")
log.append(("Final clean rows",len(df)))
df.to_csv("data/clean/retail_clean.csv",index=False)
pd.DataFrame(log,columns=["Step","Result"]).to_csv("data/clean/cleaning_log.csv",index=False)
for s,r in log: print(f"{s}: {r}")
