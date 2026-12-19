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
df=pd.read_csv(os.path.join(ROOT,"data/raw/airbnb_bangkok_listings.csv"))
df=df[df.price.between(100,30000)]
room=df.groupby("room_type").agg(listings=("id","count"),median_price_thb=("price","median")).sort_values("listings",ascending=False)
multi_share=(df.calculated_host_listings_count>=5).mean()*100
entire_share=(df.room_type=="Entire home/apt").mean()*100
top=df.groupby("neighbourhood").size().nlargest(8).sort_values()
fig,ax=plt.subplots(1,2,figsize=(10,4))
room["listings"].plot.bar(ax=ax[0],color=ACC); ax[0].set_title("Listings by room type"); ax[0].tick_params(axis="x",rotation=20)
top.plot.barh(ax=ax[1],color=ACC2); ax[1].set_title("Top neighbourhoods by listings")
save(fig,"airbnb_market.png")
res={"listings_analysed":int(len(df)),"entire_home_share_pct":round(entire_share,1),
 "median_price_thb":float(df.price.median()),"listings_by_hosts_with_5plus_pct":round(multi_share,1),
 "top_neighbourhood":str(top.index[-1]),"top_neighbourhood_listings":int(top.iloc[-1])}
res["insight"]=f"This is no longer a spare-room economy: {res['entire_home_share_pct']}% of Bangkok listings are entire homes and {res['listings_by_hosts_with_5plus_pct']}% belong to hosts running 5+ listings - professional operators, competing with hotels."
res["recommendation"]="Hosts should benchmark against serviced apartments (not other hosts) on price and minimum-stay rules; regulators should treat multi-listing hosts as businesses."
dump(res)
