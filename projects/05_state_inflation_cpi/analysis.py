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
df=pd.read_csv(os.path.join(ROOT,"data/raw/cpi_state_monthly_extract.csv"),parse_dates=["date"])
gen=df[(df.commodity_group=="General Index (All Groups)")&(df.state_name!="All India")]
recent=gen[gen.date>="2024-01-01"].groupby("state_name")["inflation_rate"].mean().dropna().sort_values()
veg=df[(df.commodity_group=="Vegetables")&(df.state_name=="All India")].set_index("date")["inflation_rate"]
fig,ax=plt.subplots(1,2,figsize=(10,4.4))
recent.tail(8).plot.barh(ax=ax[0],color="#991b1b"); ax[0].set_title("Highest avg inflation by state, 2024-25 (%)")
recent.head(8).plot.barh(ax=ax[1],color=ACC); ax[1].set_title("Lowest avg inflation by state, 2024-25 (%)")
save(fig,"cpi_states.png")
res={"months":f"{gen.date.min().date()} to {gen.date.max().date()}","states":int(gen.state_name.nunique()),
 "highest_state":str(recent.index[-1]),"highest_avg_pct":round(recent.iloc[-1],2),
 "lowest_state":str(recent.index[0]),"lowest_avg_pct":round(recent.iloc[0],2),
 "vegetable_inflation_max_pct":round(veg.max(),1),"vegetable_inflation_min_pct":round(veg.min(),1)}
res["insight"]=f"There is no single Indian inflation rate: since 2024, average CPI inflation ran at {res['highest_avg_pct']}% in {res['highest_state']} but only {res['lowest_avg_pct']}% in {res['lowest_state']} - and vegetable inflation swung between {res['vegetable_inflation_min_pct']}% and {res['vegetable_inflation_max_pct']}%, so food shocks hit states very unevenly."
res["recommendation"]="Salary revisions, pricing and welfare indexation should use state-level CPI, not the national headline."
dump(res)
