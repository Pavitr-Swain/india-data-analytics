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
df=pd.read_csv(os.path.join(ROOT,"data/raw/plfs_published_aggregates.csv"))
fig,ax=plt.subplots(figsize=(10,4.2))
ax.plot(df.period,df.lfpr_persons,marker="o",color=ACC,linewidth=2.5,label="LFPR - all persons (15+)")
ax.plot(df.period,df.lfpr_female,marker="o",color=ACC2,linewidth=2.5,label="LFPR - women (15+)")
ax.plot(df.period,df.unemployment_rate,marker="o",color="#991b1b",linewidth=2.5,label="Unemployment rate")
ax.set_ylabel("%"); ax.set_title("PLFS: participation up, unemployment down - led by women"); ax.legend(frameon=False)
save(fig,"plfs_trends.png")
a,b=df.iloc[0],df.iloc[2]  # 2017-18 -> 2023-24, comparable usual-status rounds
res={"lfpr_2017_18":float(a.lfpr_persons),"lfpr_2023_24":float(b.lfpr_persons),
 "female_lfpr_2017_18":float(a.lfpr_female),"female_lfpr_2023_24":float(b.lfpr_female),
 "ur_2017_18":float(a.unemployment_rate),"ur_2023_24":float(b.unemployment_rate)}
res["insight"]=f"India's participation story is a women's story: female LFPR jumped {res['female_lfpr_2017_18']}% to {res['female_lfpr_2023_24']}% (2017-18 to 2023-24) while unemployment fell {res['ur_2017_18']}% to {res['ur_2023_24']}% - the next question is job quality, not job count."
res["recommendation"]="Policy and hiring programmes should target formalising women's work (regular wages, social security) rather than only counting participation."
dump(res)
