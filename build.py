import nbformat as nbf
nb=nbf.v4.new_notebook(); C=[]
M=lambda s:C.append(nbf.v4.new_markdown_cell(s)); P=lambda s:C.append(nbf.v4.new_code_cell(s))
M("""# What does Christmas Day do to the number of births? US daily births, 2000-2014
Data: Social Security Administration daily birth counts, as compiled by FiveThirtyEight (`births/US_births_2000-2014_SSA.csv`, CC BY 4.0).
Source: https://github.com/fivethirtyeight/data/tree/master/births (retrieved 25 December 2026).""")
P("""import numpy as np, pandas as pd, matplotlib.pyplot as plt
d=pd.read_csv("data/US_births_2000-2014_SSA.csv")
d["date"]=pd.to_datetime(dict(year=d.year,month=d.month,day=d.date_of_month))
assert (d.date.dt.dayofweek+1==d.day_of_week).all()
n=len(d); print("days",n,"| from",d.date.min().date(),"to",d.date.max().date(),"| missing days",len(pd.date_range(d.date.min(),d.date.max()))-d.date.nunique())
print("total births %d, mean per day %.0f, min %d (%s), max %d (%s)"%(d.births.sum(),d.births.mean(),d.births.min(),d.date[d.births.idxmin()].date(),d.births.max(),d.date[d.births.idxmax()].date()))""")
M("## 1. The raw picture")
P("""wd=d.groupby("day_of_week").births.mean(); print("mean births Mon..Sun:",wd.round(0).astype(int).tolist())
cal=d.groupby([d.month,d.date_of_month]).births.mean()
print("lowest calendar days (month, day):"); print(cal.nsmallest(6).round(0).astype(int).to_string())
xmas=d[(d.month==12)&(d.date_of_month==25)]
print("Christmas mean %.0f, all-day mean %.0f, raw gap %.1f%%"%(xmas.births.mean(),d.births.mean(),100*(xmas.births.mean()/d.births.mean()-1)))""")
M(r"""## 2. A model that separates the holiday from the calendar
A raw average mixes the holiday with the weekday it happens to fall on and with the season. Fit on the log scale:
$$\log y_t=\alpha_{\text{year},\,\text{weekday}}+\sum_{k=1}^{6}\left[a_k\cos\frac{2\pi k t}{365.25}+b_k\sin\frac{2\pi k t}{365.25}\right]+\sum_h \delta_h\,I_h(t)+\varepsilon_t .$$
The first term gives every year its own weekly pattern, the harmonics carry the season and $I_h(t)$ marks day $t$ as holiday $h$. A holiday's effect in per cent is $100\,(e^{\delta_h}-1)$. It compares the day with an ordinary day of the same year, weekday and season.""")
P("""def nth(y,m,wday,k):
    days=pd.date_range(f"{y}-{m:02d}-01",periods=31); days=days[(days.month==m)&(days.dayofweek==wday)]; return days[k]
H={}
fixed={"Christmas Day":(12,25),"Christmas Eve":(12,24),"26 December":(12,26),"New Year's Day":(1,1),"New Year's Eve":(12,31),"4 July":(7,4),"Valentine's Day":(2,14),"Halloween":(10,31)}
for name,(m,dd) in fixed.items(): H[name]=((d.month==m)&(d.date_of_month==dd)).to_numpy()
for name,m,w,k,off in [("Thanksgiving",11,3,3,0),("Day after Thanksgiving",11,3,3,1),("Labor Day",9,0,0,0),("Memorial Day",5,0,-1,0)]:
    H[name]=d.date.isin([nth(y,m,w,k)+pd.Timedelta(days=off) for y in range(2000,2015)]).to_numpy()
H["Friday the 13th"]=((d.date_of_month==13)&(d.day_of_week==5)).to_numpy()
names=list(H); Hm=np.column_stack([H[k] for k in names]).astype(float)
cell=pd.get_dummies(d.year*10+d.day_of_week).to_numpy(float)
t=d.date.dt.dayofyear.to_numpy()
F=np.column_stack([f(2*np.pi*k*t/365.25) for k in range(1,7) for f in (np.cos,np.sin)])
y=np.log(d.births.to_numpy())
X=np.column_stack([cell,F,Hm])
beta=np.linalg.lstsq(X,y,rcond=None)[0]; delta=beta[-len(names):]
res=y-X@beta; print("parameters",X.shape[1],"| R^2 = %.3f | residual sd %.3f (log scale)"%(1-res.var()/y.var(),res.std()))""")
M("""## 3. Holiday effects with intervals
Days within a year are correlated, so the bootstrap resamples whole years (2,000 times) and refits.""")
P("""rng=np.random.default_rng(25)
idx={yr:np.where(d.year==yr)[0] for yr in range(2000,2015)}
XtX={yr:X[i].T@X[i] for yr,i in idx.items()}; Xty={yr:X[i].T@y[i] for yr,i in idx.items()}
boot=[]
for b in range(2000):
    w=np.bincount(rng.integers(0,15,15),minlength=15)
    A=sum(wi*XtX[2000+j] for j,wi in enumerate(w)); c=sum(wi*Xty[2000+j] for j,wi in enumerate(w))
    boot.append(np.linalg.lstsq(A,c,rcond=None)[0][-len(names):])
lo,hi=np.percentile(boot,[2.5,97.5],axis=0)
pc=lambda v:100*(np.exp(v)-1)
E=pd.DataFrame({"day":names,"effect_pct":pc(delta),"low":pc(lo),"high":pc(hi)}).sort_values("effect_pct").reset_index(drop=True)
print(E.round(1).to_string(index=False)); E.round(2).to_csv("holiday_effects.csv",index=False)""")
M("## 4. Is the Christmas effect stable from year to year?\nFor each 25 December, compare the observed count with what the model expects for that date without the Christmas term.")
P("""i=names.index("Christmas Day"); m=H["Christmas Day"]
expected=np.exp(X[m]@beta-delta[i]); obs=d.births[m].to_numpy()
Y=pd.DataFrame({"year":d.year[m].to_numpy(),"weekday":d.date[m].dt.day_name().to_numpy(),"observed":obs,"expected":expected.round(0).astype(int),"gap_pct":(100*(obs/expected-1)).round(1)})
print(Y.to_string(index=False)); Y.to_csv("christmas_by_year.csv",index=False)
print("gap range %.1f%% to %.1f%%; fewer births than expected: %.0f per Christmas on average"%(Y.gap_pct.max(),Y.gap_pct.min(),(expected-obs).mean()))""")
P("""wk=Y.weekday.isin(["Saturday","Sunday"])
for label,g in [("weekday",Y[~wk]),("weekend",Y[wk])]:
    print("Christmas on a %s: %d years, mean gap %.1f%% (range %.1f%% to %.1f%%)"%(label,len(g),g.gap_pct.mean(),g.gap_pct.max(),g.gap_pct.min()))""")
M("""The gap is far larger when Christmas falls on a weekday, so the single effect in section 3 is an average over two different situations. Weekends already have few births, which leaves less to move.""")
M("""## 5. Out-of-sample check
Ten folds of whole calendar weeks are held out in turn. Holding out weeks keeps the other days of a holiday week from leaking into the test.""")
P("""week=((d.date-d.date.min()).dt.days//7).to_numpy()
fold=rng.permutation(week.max()+1)[week]%10
for label,Z in [("year x weekday",cell),("+ season",np.column_stack([cell,F])),("+ holidays",X)]:
    p=np.empty(n)
    for k in range(10):
        tr=fold!=k; p[~tr]=Z[~tr]@np.linalg.lstsq(Z[tr],y[tr],rcond=None)[0]
    e=np.abs(np.exp(p)/d.births-1)*100; hol=Hm[:,[j for j,v in enumerate(names) if v!="Friday the 13th"]].any(axis=1)
    print("%-15s mean absolute error %.2f%% all days, %.1f%% on holidays"%(label,e.mean(),e[hol].mean()))""")
P("""fig,ax=plt.subplots(2,1,figsize=(12,8))
ax[0].plot(range(len(cal)),cal.values,lw=1); ax[0].set_title("average births by calendar day, 2000-2014"); ax[0].set_xlabel("day of year")
ax[1].barh(E.day,E.effect_pct,xerr=[E.effect_pct-E.low,E.high-E.effect_pct],capsize=3); ax[1].invert_yaxis(); ax[1].axvline(0,c="k",lw=.8); ax[1].set_xlabel("% change against a comparable ordinary day")
plt.tight_layout(); fig.savefig("figures/holiday_effects.png",dpi=120); plt.show()""")
M("""## Limits
United States only, 2000 to 2014. These are counts by date of birth with no information on how labour started, so the data cannot show why holidays have fewer births. Scheduled inductions and caesarean deliveries being booked away from holidays is the likely explanation, but it is not tested here. The model assumes a holiday has the same proportional effect every year, which section 4 shows is not true for Christmas. Neighbouring days that absorb moved births are part of the ordinary baseline, except those listed.""")
nb.cells=C; nbf.write(nb,"us_births_holidays.ipynb")
