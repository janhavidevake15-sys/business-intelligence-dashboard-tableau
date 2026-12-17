"""Render Tableau-style dashboard images from the clean CSV (matplotlib)."""
import pandas as pd, numpy as np, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.colors import LinearSegmentedColormap

df = pd.read_csv("data/clean/retail_clean.csv", parse_dates=["Order Date"])
BLUE, ORANGE, INK, MUTED, GRID, BG = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6", "#ffffff"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":GRID,"axes.labelcolor":MUTED,
    "xtick.color":MUTED,"ytick.color":MUTED,"axes.titleweight":"bold","axes.titlesize":11,
    "axes.titlecolor":INK,"axes.titlelocation":"left","figure.facecolor":BG,"axes.facecolor":BG})
def inr(v,_=None):
    a=abs(v); sg="-" if v<0 else ""
    if a>=1e7: return f"{sg}₹{a/1e7:.1f}Cr"
    if a>=1e5: return f"{sg}₹{a/1e5:.1f}L"
    if a>=1e3: return f"{sg}₹{a/1e3:.0f}K"
    return f"{sg}₹{a:.0f}"
def clean(ax, grid="y"):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID); ax.spines["bottom"].set_color(GRID)
    ax.grid(axis=grid,color=GRID,lw=0.7); ax.set_axisbelow(True); ax.tick_params(length=0)

# ---- aggregates ----
tot_s, tot_p, n_ord, n_cust = df.Sales.sum(), df.Profit.sum(), df["Order ID"].nunique(), df["Customer ID"].nunique()
margin = tot_p/tot_s*100
monthly = df.set_index("Order Date").resample("MS").agg({"Sales":"sum","Profit":"sum"})
cat = df.groupby("Category")[["Sales","Profit"]].sum().sort_values("Sales")
sub = df.groupby("Sub-Category")[["Sales","Profit"]].sum().sort_values("Profit")
seg = df.groupby("Segment").agg(Sales=("Sales","sum"),Profit=("Profit","sum"),Customers=("Customer ID","nunique"))
seg["Margin"]=seg.Profit/seg.Sales*100
cust = df.groupby(["Customer ID","Customer Name"]).agg(Sales=("Sales","sum"),Orders=("Order ID","nunique")).reset_index()
top10 = cust.sort_values("Sales",ascending=False).head(10).iloc[::-1]
reg = df.groupby("Region")[["Sales","Profit"]].sum().sort_values("Sales")
reg["Margin"]=reg.Profit/reg.Sales*100
state = df.groupby("State").Sales.sum().sort_values().tail(8)
heat = df.pivot_table(index="Region",columns="Category",values="Sales",aggfunc="sum")
disc = df.assign(D=pd.cut(df.Discount,[-.01,0,.1,.2,.3,.5],labels=["0%","≤10%","≤20%","≤30%","≤40%"])).groupby("D",observed=True).apply(lambda g:g.Profit.sum()/g.Sales.sum()*100)
yr = df.groupby("Year").Sales.sum()
q4 = df[df.Month.isin([10,11,12])].Sales.sum()/tot_s*100
top10_share = cust.sort_values("Sales",ascending=False).head(10).Sales.sum()/tot_s*100
rep = (cust.Orders>1).mean()*100
neg_sub = sub[sub.Profit<0].index.tolist()
insights = [
 f"Total sales ₹{tot_s/1e7:.2f} Cr with profit ₹{tot_p/1e5:.1f} L (margin {margin:.1f}%).",
 f"{reg.Sales.idxmax()} region leads sales (₹{reg.Sales.max()/1e5:.0f} L); {reg.Margin.idxmin()} has the lowest margin ({reg.Margin.min():.1f}%).",
 f"{cat.Sales.idxmax()} is the top category (₹{cat.Sales.max()/1e5:.0f} L sales); best profit sub-category: {sub.Profit.idxmax()}.",
 (f"Loss-making sub-category: {', '.join(neg_sub)}." if neg_sub else f"Weakest sub-category: {sub.Profit.idxmin()} (₹{sub.Profit.min()/1e3:.0f} K profit)."),
 f"Margin falls from {disc.iloc[0]:.1f}% (no discount) to {disc.iloc[-1]:.1f}% at 30-40% discount.",
 f"Oct–Dec drives {q4:.0f}% of sales (seasonal peak).",
 f"Top 10 customers give {top10_share:.0f}% of sales; {rep:.0f}% of customers ordered more than once.",
]
json.dump({"insights":insights,"kpi":{"sales":float(tot_s),"profit":float(tot_p),"orders":int(n_ord),"customers":int(n_cust),"margin":float(margin)}},open("docs/insights.json","w"),indent=1,ensure_ascii=False)
print("\n".join(insights))

def kpi(fig, x, label, val, w=0.2):
    fig.patches.append(plt.Rectangle((x,0.825),w-0.012,0.085,transform=fig.transFigure,fc="#f5f7fa",ec=GRID,lw=1))
    fig.text(x+0.012,0.895,label,fontsize=9,color=MUTED,va="top")
    fig.text(x+0.012,0.837,val,fontsize=18,fontweight="bold",color=INK,va="bottom")
def header(fig,title,sub):
    fig.text(0.02,0.98,title,fontsize=18,fontweight="bold",color=INK,va="top")
    fig.text(0.02,0.94,sub,fontsize=9.5,color=MUTED,va="top")
def barh(ax,labels,vals,color=BLUE,fmt=inr,neg=False):
    cols=[ORANGE if (neg and v<0) else color for v in vals]
    ax.barh(labels,vals,color=cols,height=0.62)
    m=max(abs(np.array(vals)))
    for i,v in enumerate(vals):
        ax.text(max(v,0)+m*0.015,i,fmt(v),va="center",ha="left",fontsize=8.5,color=INK)
    clean(ax,"x"); ax.grid(False); ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.set_xlim(min(0,min(vals))*1.1,m*1.25)
    ax.axvline(0,color=MUTED,lw=0.8)
SUB="Retail sales 2024–2025 · India · Source: retail_clean.csv · Tableau-style layout (rendered with Python)"

# ---------- 1. SALES ----------
fig=plt.figure(figsize=(16,9)); header(fig,"Sales Performance",SUB)
for i,(l,v) in enumerate([("Total Sales",inr(tot_s)),("Total Profit",inr(tot_p)),("Profit Margin",f"{margin:.1f}%"),("Orders",f"{n_ord:,}"),("Customers",f"{n_cust}")]): kpi(fig,0.02+i*0.196,l,v,0.196)
gs=fig.add_gridspec(2,3,left=0.05,right=0.98,top=0.78,bottom=0.07,hspace=0.42,wspace=0.35)
ax=fig.add_subplot(gs[0,:2]); ax.plot(monthly.index,monthly.Sales,color=BLUE,lw=2); ax.set_title("Monthly Sales Trend"); ax.yaxis.set_major_formatter(FuncFormatter(inr)); clean(ax)
pk=monthly.Sales.idxmax(); ax.scatter([pk],[monthly.Sales.max()],color=BLUE,s=40,zorder=3,ec=BG,lw=2); ax.annotate(f"Peak {pk:%b %Y}\n{inr(monthly.Sales.max())}",(pk,monthly.Sales.max()),xytext=(10,-2),textcoords="offset points",fontsize=8.5,color=INK,va="top")
ax=fig.add_subplot(gs[0,2]); ax.set_title("Sales by Category"); barh(ax,cat.index,cat.Sales.values)
ax=fig.add_subplot(gs[1,:2]); ax.plot(monthly.index,monthly.Profit,color=BLUE,lw=2); ax.axhline(0,color=MUTED,lw=0.8); ax.set_title("Monthly Profit Trend"); ax.yaxis.set_major_formatter(FuncFormatter(inr)); clean(ax)
ax=fig.add_subplot(gs[1,2]); ax.set_title("Profit by Sub-Category (orange = loss)"); barh(ax,sub.index,sub.Profit.values,neg=True)
fig.savefig("dashboards/1_sales_dashboard.png",dpi=150); plt.close(fig)

# ---------- 2. CUSTOMER ----------
fig=plt.figure(figsize=(16,9)); header(fig,"Customer Analysis",SUB)
for i,(l,v) in enumerate([("Customers",f"{n_cust}"),("Avg Sales / Customer",inr(tot_s/n_cust)),("Repeat Customers",f"{rep:.0f}%"),("Top-10 Share of Sales",f"{top10_share:.0f}%"),("Avg Orders / Customer",f"{n_ord/n_cust:.1f}")]): kpi(fig,0.02+i*0.196,l,v,0.196)
gs=fig.add_gridspec(2,3,left=0.14,right=0.98,top=0.78,bottom=0.07,hspace=0.42,wspace=0.38)
ax=fig.add_subplot(gs[:,0]); ax.set_title("Top 10 Customers by Sales"); barh(ax,top10["Customer Name"]+" ("+top10["Customer ID"].str[-4:]+")",top10.Sales.values)
ax=fig.add_subplot(gs[0,1]); ax.set_title("Sales by Segment"); s=seg.sort_values("Sales"); barh(ax,s.index,s.Sales.values)
ax=fig.add_subplot(gs[0,2]); ax.set_title("Profit Margin % by Segment"); s=seg.sort_values("Margin"); barh(ax,s.index,s.Margin.values,fmt=lambda v:f"{v:.1f}%"); pass
ax=fig.add_subplot(gs[1,1]); ax.set_title("Customers by Segment"); s=seg.sort_values("Customers"); ax.barh(s.index,s.Customers,color=BLUE,height=0.62); [ax.text(v+1,i,str(v),va="center",fontsize=8.5) for i,v in enumerate(s.Customers)]; clean(ax,"x")
ax=fig.add_subplot(gs[1,2]); ax.set_title("Orders per Customer (distribution)"); ax.hist(cust.Orders,bins=range(1,int(cust.Orders.max())+2),color=BLUE,rwidth=0.82,align="left"); ax.set_xlabel("Orders"); ax.set_ylabel("Customers"); clean(ax)
fig.savefig("dashboards/2_customer_dashboard.png",dpi=150); plt.close(fig)

# ---------- 3. REGIONAL ----------
fig=plt.figure(figsize=(16,9)); header(fig,"Regional Analysis",SUB)
for i,(rg,r) in enumerate(reg.sort_values("Sales",ascending=False).iterrows()): kpi(fig,0.02+i*0.245,f"{rg} · Sales / Margin",f"{inr(r.Sales)}  ·  {r.Margin:.1f}%",0.245)
gs=fig.add_gridspec(2,3,left=0.07,right=0.98,top=0.78,bottom=0.07,hspace=0.42,wspace=0.38)
ax=fig.add_subplot(gs[0,0]); ax.set_title("Sales by Region"); barh(ax,reg.index,reg.Sales.values)
ax=fig.add_subplot(gs[0,1]); ax.set_title("Profit Margin % by Region"); s=reg.sort_values("Margin"); barh(ax,s.index,s.Margin.values,fmt=lambda v:f"{v:.1f}%"); pass
ax=fig.add_subplot(gs[:,2]); ax.set_title("Top 8 States by Sales"); barh(ax,state.index,state.values)
ax=fig.add_subplot(gs[1,:2]); ax.set_title("Sales Heatmap: Region × Category")
cm=LinearSegmentedColormap.from_list("b",["#e8f1fc","#257de0","#0b3d78"]); im=ax.imshow(heat.values,cmap=cm,aspect="auto")
ax.set_xticks(range(heat.shape[1]),heat.columns); ax.set_yticks(range(heat.shape[0]),heat.index)
for i in range(heat.shape[0]):
    for j in range(heat.shape[1]):
        v=heat.values[i,j]; ax.text(j,i,inr(v),ha="center",va="center",fontsize=10,color="white" if v>heat.values.max()*0.45 else INK)
for s_ in ax.spines.values(): s_.set_visible(False)
ax.tick_params(length=0)
fig.savefig("dashboards/3_regional_dashboard.png",dpi=150); plt.close(fig)

# ---------- 4. EXECUTIVE DASHBOARD (all-in-one, with filter panel + insights) ----------
fig=plt.figure(figsize=(16,9)); header(fig,"Business Intelligence Dashboard — Executive View",SUB)
for i,(l,v) in enumerate([("Total Sales",inr(tot_s)),("Total Profit",inr(tot_p)),("Profit Margin",f"{margin:.1f}%"),("Orders",f"{n_ord:,}")]): kpi(fig,0.02+i*0.165,l,v,0.165)
# filter panel (mock of Tableau quick filters)
fig.patches.append(plt.Rectangle((0.69,0.60),0.29,0.32,transform=fig.transFigure,fc="#f5f7fa",ec=GRID,lw=1))
fig.text(0.70,0.91,"Filters (Tableau quick filters)",fontsize=10,fontweight="bold",va="top")
fl=[("Year","☑ 2024   ☑ 2025"),("Region","☑ West ☑ North ☑ South ☑ East"),("Segment","☑ Consumer ☑ Corporate ☑ Home Office"),("Category","☑ Technology ☑ Furniture ☑ Office Supplies"),("Order Date","2024-01-01  ━━━━━━━━●  2025-12-31")]
for i,(a,b) in enumerate(fl):
    y=0.875-i*0.056; fig.text(0.70,y,a,fontsize=8.5,color=MUTED,va="top"); fig.text(0.70,y-0.02,b,fontsize=8.5,color=INK,va="top")
gs=fig.add_gridspec(2,3,left=0.05,right=0.98,top=0.78,bottom=0.06,hspace=0.45,wspace=0.35)
ax=fig.add_subplot(gs[0,:2]); ax.plot(monthly.index,monthly.Sales,color=BLUE,lw=2); ax.set_title("Monthly Sales"); ax.yaxis.set_major_formatter(FuncFormatter(inr)); clean(ax); ax.set_position([0.05,0.40,0.60,0.38])
ax=fig.add_subplot(gs[1,0]); ax.set_title("Sales by Region"); barh(ax,reg.index,reg.Sales.values); ax.set_position([0.07,0.07,0.17,0.25])
ax=fig.add_subplot(gs[1,1]); ax.set_title("Profit by Sub-Category"); barh(ax,sub.index,sub.Profit.values,neg=True); ax.set_position([0.33,0.07,0.17,0.25])
ax=fig.add_subplot(gs[1,2]); ax.set_title("Sales by Segment"); s=seg.sort_values("Sales"); barh(ax,s.index,s.Sales.values); ax.set_position([0.58,0.07,0.10,0.25])
fig.text(0.70,0.56,"Key Business Insights",fontsize=11,fontweight="bold",va="top")
import textwrap
y=0.525
for t in insights:
    w=textwrap.fill("•  "+t,52); fig.text(0.70,y,w,fontsize=8.6,color=INK,va="top"); y-=0.0185*(w.count("\n")+1)+0.014
fig.savefig("dashboards/4_executive_dashboard.png",dpi=150); plt.close(fig)
