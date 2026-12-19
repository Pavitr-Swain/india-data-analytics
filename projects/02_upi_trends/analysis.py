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
df=pd.read_csv(os.path.join(ROOT,"data/raw/upi_annual_npci.csv"))
df["avg_ticket_inr"]=df.value_inr_trillion*1e12/(df.volume_billion*1e9)
fig,ax=plt.subplots(figsize=(10,4.2))
ax.bar(df.year,df.volume_billion,color=ACC,label="Transactions (billion)")
ax.set_ylabel("billion transactions"); ax.set_title("UPI volume keeps climbing; average ticket keeps shrinking")
ax2=ax.twinx(); ax2.plot(df.year,df.avg_ticket_inr,color=ACC2,marker="o",linewidth=2.5,label="Avg ticket (INR)")
ax2.set_ylabel("average ticket (INR)")
save(fig,"upi_growth.png")
a,b=df.iloc[0],df.iloc[-1]
res={"years":f"{int(a.year)}-{int(b.year)}","volume_2025_bn":float(b.volume_billion),"value_2025_inr_trillion":float(b.value_inr_trillion),
 "avg_ticket_first":round(a.avg_ticket_inr),"avg_ticket_last":round(b.avg_ticket_inr),
 "volume_growth_pct":round(100*(b.volume_billion/a.volume_billion-1),1),"value_growth_pct":round(100*(b.value_inr_trillion/a.value_inr_trillion-1),1)}
res["insight"]=f"UPI growth is a small-ticket story: volume rose {res['volume_growth_pct']}% (2023-25) while value rose {res['value_growth_pct']}%, so the average ticket fell from Rs {res['avg_ticket_first']} to Rs {res['avg_ticket_last']} - chai-stall payments, not big transfers, drive the rail."
res["recommendation"]="Fintechs should optimise for sub-Rs 500 merchant payments (speed, offline tolerance, vernacular UX), not high-value transfer features."
dump(res)
