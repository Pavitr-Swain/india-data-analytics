import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
INK="#1a2332"; ACC="#2563eb"; ACC2="#b45309"; GREY="#64748b"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":"#cbd5e1","axes.labelcolor":INK,"text.color":INK,"xtick.color":GREY,"ytick.color":GREY,"figure.facecolor":"white","axes.facecolor":"white"})
def save(fig,name):
    os.makedirs(os.path.join(HERE,"charts"),exist_ok=True)
    fig.tight_layout(); fig.savefig(os.path.join(HERE,"charts",name),dpi=160,bbox_inches="tight"); plt.close(fig)
def dump(d):
    json.dump(d,open(os.path.join(HERE,"results.json"),"w"),indent=2)
    print(json.dumps(d,indent=2))

import pandas as pd
df=pd.read_csv(os.path.join(ROOT,"data/raw/telco_churn.csv"))
df["churned"]=(df.Churn=="Yes").astype(int)
contract=df.groupby("Contract")["churned"].mean()*100
tenure=df.groupby(pd.cut(df.tenure,[0,6,12,24,72],labels=["0-6m","7-12m","13-24m","25m+"]),observed=True)["churned"].mean()*100
fig,ax=plt.subplots(1,2,figsize=(10,4))
contract.plot.bar(ax=ax[0],color=["#991b1b",ACC2,ACC]); ax[0].set_title("Churn rate by contract"); ax[0].set_ylabel("% churned"); ax[0].tick_params(axis="x",rotation=15)
tenure.plot.bar(ax=ax[1],color=ACC); ax[1].set_title("Churn rate by tenure"); ax[1].set_ylabel("% churned"); ax[1].tick_params(axis="x",rotation=0)
save(fig,"churn_drivers.png")
res={"customers":int(len(df)),"overall_churn_pct":round(df.churned.mean()*100,1),
 "month_to_month_churn_pct":round(contract["Month-to-month"],1),"two_year_churn_pct":round(contract["Two year"],1),
 "churn_first_6m_pct":round(tenure["0-6m"],1),"churn_25m_plus_pct":round(tenure["25m+"],1)}
res["insight"]=f"Churn is decided early and by contract: month-to-month customers churn at {res['month_to_month_churn_pct']}% vs {res['two_year_churn_pct']}% on two-year plans, and {res['churn_first_6m_pct']}% of customers in their first 6 months leave vs {res['churn_25m_plus_pct']}% after two years."
res["recommendation"]="Spend retention budget in months 1-6 (onboarding, first-bill shock calls) and convert month-to-month users to annual plans before month 6."
dump(res)
