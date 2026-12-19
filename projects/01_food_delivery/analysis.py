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

import pandas as pd, numpy as np
df=pd.read_csv(os.path.join(ROOT,"data/raw/food_delivery_train.csv"))
df["mins"]=df["Time_taken(min)"].astype(str).str.extract(r"(\d+)")[0].astype(float)
df["Road_traffic_density"]=df["Road_traffic_density"].astype(str).str.strip()
df["multiple_deliveries"]=pd.to_numeric(df["multiple_deliveries"],errors="coerce")
# haversine distance restaurant -> customer (km)
def hav(lat1,lon1,lat2,lon2):
    R=6371; p=np.radians
    a=np.sin(p(lat2-lat1)/2)**2+np.cos(p(lat1))*np.cos(p(lat2))*np.sin(p(lon2-lon1)/2)**2
    return 2*R*np.arcsin(np.sqrt(a))
df["distance_km"]=hav(df.Restaurant_latitude,df.Restaurant_longitude,df.Delivery_location_latitude,df.Delivery_location_longitude)
df=df[(df.distance_km<60)&(df.mins.between(5,90))]
traffic=df.groupby("Road_traffic_density")["mins"].mean().reindex(["Low","Medium","High","Jam"])
batch=df.groupby(df.multiple_deliveries.clip(upper=2))["mins"].mean()
fig,ax=plt.subplots(1,2,figsize=(10,4))
traffic.plot.bar(ax=ax[0],color=[ACC,ACC,ACC2,"#991b1b"]); ax[0].set_title("Avg delivery time by traffic"); ax[0].set_ylabel("minutes"); ax[0].tick_params(axis="x",rotation=0)
batch.plot.bar(ax=ax[1],color=ACC); ax[1].set_title("Avg time by orders batched per rider"); ax[1].set_ylabel("minutes"); ax[1].set_xlabel("multiple deliveries (2 = 2+)"); ax[1].tick_params(axis="x",rotation=0)
save(fig,"delivery_time_drivers.png")
res={"rows":int(len(df)),"avg_mins":round(df.mins.mean(),1),
 "traffic_low":round(traffic["Low"],1),"traffic_jam":round(traffic["Jam"],1),
 "single_order_mins":round(batch.loc[0],1),"batched_2plus_mins":round(batch.loc[2],1),
 "corr_distance_time":round(df[["distance_km","mins"]].corr().iloc[0,1],2)}
res["insight"]=f"Batching, not distance, is the silent SLA killer: orders carried with 2+ other deliveries average {res['batched_2plus_mins']} min vs {res['single_order_mins']} min solo, a bigger penalty than Jam traffic ({res['traffic_jam']} vs {res['traffic_low']} min in Low)."
res["recommendation"]="Cap batching at 1 extra order during peak/Jam conditions and price the promise time by traffic state, not distance alone."
dump(res)
