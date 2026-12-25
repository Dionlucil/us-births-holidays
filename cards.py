import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NAVY="#111b2e"; BG="#f7f8fc"; INK="#1c2942"; GREY="#5b6b87"; OR="#e2552f"
SRC="Data: SSA daily births 2000-2014, compiled by FiveThirtyEight (CC BY 4.0)"
def T(f,x,y,s,size,c=INK,w="normal",ha="left"): f.text(x/1080,1-y/1080,s,fontsize=size*0.98,color=c,fontweight=w,ha=ha,va="center",linespacing=1.55)
def card(n,title,sub):
    f=plt.figure(figsize=(10.8,10.8),dpi=100,facecolor=BG)
    f.add_artist(Rectangle((0,1-38/1080),1,38/1080,color=NAVY,transform=f.transFigure))
    T(f,65,110,title,29,NAVY,"bold"); T(f,65,205,sub,17.5,GREY); T(f,65,1032,SRC,11.5,GREY); T(f,1015,1032,f"{n}/4",12.5,GREY,ha="right"); return f
def save(f,name):
    f.savefig("cards/"+name+".png",dpi=100,facecolor=BG); plt.close(f); Image.open("cards/"+name+".png").convert("RGB").save("cards/"+name+".jpg",quality=95)
def axes(f,r):
    a=f.add_axes(r,facecolor=BG); a.spines[["top","right"]].set_visible(False); a.tick_params(labelsize=13); return a
d=pd.read_csv("data/US_births_2000-2014_SSA.csv")
cal=d.groupby(["month","date_of_month"]).births.mean()
f=card(1,"What does Christmas do\nto the birth rate?","United States, every day from 2000 to 2014.")
for xx,big,small in [(65,"5,479","days of\nbirth counts"),(415,"11,350","births on an\naverage day"),(765,"6,438","births on an average\n25 December")]:
    T(f,xx,330,big,34,OR,"bold"); T(f,xx,420,small,16,INK)
a=axes(f,[0.11,0.12,0.84,0.38]); v=cal.to_numpy(); keys=list(cal.index); a.plot(v,color=NAVY,lw=1.3)
for m,dd,lab,dx,dy in [(1,1,"1 Jan",12,-150),(7,4,"4 July",8,-550),(12,25,"25 Dec",-62,-100)]:
    i=keys.index((m,dd)); a.scatter([i],[v[i]],color=OR,zorder=3); a.text(i+dx,v[i]+dy,lab,fontsize=13,color=OR)
starts=[keys.index((m,1)) for m in range(1,13)]; a.set_xticks(starts,"J F M A M J J A S O N D".split())
a.set_ylabel("average births per calendar day",fontsize=14); save(f,"card1_question")
f=card(2,"Method and equations","Compare each holiday with an ordinary day of the same kind.")
def H(y_,s): T(f,65,y_,s,19.5,OR,"bold")
H(275,"Log-linear model of daily births")
T(f,65,360,r"$\log y_t=\alpha_{year,weekday}+s(t)+\sum_h\delta_h\,I_h(t)+\varepsilon_t$",23)
T(f,65,445,"Each year gets its own weekly pattern. I_h(t) is 1 on holiday h.",17)
H(540,"Season as six pairs of harmonics")
T(f,65,625,r"$s(t)=\sum_{k=1}^{6}\,a_k\cos\frac{2\pi kt}{365.25}+b_k\sin\frac{2\pi kt}{365.25}$",23)
H(725,"Holiday effect in per cent")
T(f,65,795,r"$100\,(e^{\delta_h}-1)$",25)
T(f,65,900,"Least squares, 130 parameters. Intervals from 2,000 bootstrap\nresamples of whole years. Tested on held-out calendar weeks.",17)
save(f,"card2_equations")
E=pd.read_csv("holiday_effects.csv")
f=card(3,"The holiday dip, measured","Change in births against a comparable ordinary day, with 95% intervals.")
a=axes(f,[0.31,0.22,0.64,0.54]); yy=np.arange(len(E))
a.barh(yy,E.effect_pct,color=[OR if x=="Christmas Day" else NAVY for x in E.day],xerr=[E.effect_pct-E.low,E.high-E.effect_pct],capsize=3,error_kw={"ecolor":GREY})
a.set_yticks(yy,E.day); a.invert_yaxis(); a.axvline(0,color=INK,lw=.8); a.set_xlabel("% change in births",fontsize=14)
T(f,65,945,"Thanksgiving -43.5% and Christmas Day -42.2% sit at the bottom.",17)
T(f,65,982,"Valentine's Day is the one listed date with more births (+4.9%).",15,GREY)
save(f,"card3_chart")
f=card(4,"Results","Christmas Day has far fewer births, and the weekday decides how many.")
for i,(lab,m) in enumerate([("Christmas Day, all years","-42.2%"),("95% interval","-47.2% to -35.6%"),("Christmas on a weekday (11 years)","-48.0%"),("Christmas on a weekend (4 years)","-22.1%"),("Friday the 13th","-6.2%")]):
    y=300+66*i; T(f,65,y,lab,19); T(f,1015,y,m,21,INK,"bold","right")
T(f,65,655,"Holiday terms cut the error on held-out holidays\nfrom 35.5% to 7.9%.",18.5,OR,"bold")
T(f,65,800,"Limits: US only, 2000-2014. The counts cannot say why.\nBooking inductions and caesareans around holidays is the\nlikely reason, and it is not tested here.",16.5,GREY)
T(f,65,945,"github.com/Dionlucil/us-births-holidays",24,NAVY,"bold")
save(f,"card4_results")
