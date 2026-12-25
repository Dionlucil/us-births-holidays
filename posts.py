import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LINK="github.com/Dionlucil/us-births-holidays"
li=["""Part 1 of 4. What does Christmas do to the birth rate?

I took the daily count of births in the United States for every day from 2000 to 2014, from Social Security data compiled by FiveThirtyEight. That is 5,479 days and about 62 million births.

An average day has 11,350 births. An average 25 December has 6,438, the lowest of any date in the calendar. A raw average mixes the holiday with the weekday and the season, so the next step is to separate them.

#DataScience #DataAnalysis #Statistics""",
"""Part 2 of 4. Method and equations.

I modelled the logarithm of daily births. Each year gets its own weekly pattern, the season is a sum of six pairs of sine and cosine terms, and each holiday gets an indicator variable. The holiday coefficient then compares that day with an ordinary day of the same year, weekday and season.

Days in the same year are related, so I got 95% intervals by resampling whole years 2,000 times. To check the model on data it had not seen, I held out whole calendar weeks.

#Statistics #Python #DataScience""",
"""Part 3 of 4. The holiday dip, measured.

Against a comparable ordinary day, Thanksgiving has 43.5% fewer births and Christmas Day 42.2% fewer. Labor Day, Memorial Day and New Year's Day come next. Friday the 13th is down 6.2%.

Valentine's Day goes the other way, with 4.9% more births than usual.

#DataVisualization #DataScience #DataAnalysis""",
"""Part 4 of 4. Results.

Christmas Day has 42.2% fewer births than expected (95% interval 35.6% to 47.2%). That single number hides a split. In the 11 years when it fell on a weekday the average gap was 48%, and in the 4 weekend years it was 22%, since weekends already have few births.

Adding holiday terms cut the error on held-out holidays from 35.5% to 7.9%.

Limits: US data, 2000 to 2014, and counts alone cannot say why. Planned inductions and caesareans being booked away from holidays is the likely reason, which I did not test.

Notebook, README and cards: """+LINK+"""

#DataScience #Statistics #Python"""]
x=["Part 1 of 4. What does Christmas do to births? US data, every day from 2000 to 2014: an average day has 11,350 births, an average 25 December has 6,438, the lowest date in the calendar. #DataScience #DataAnalysis",
"Part 2 of 4. Method: a log-linear model with a weekly pattern for each year, six harmonics for the season and a term for each holiday. 95% intervals from resampling whole years 2,000 times. #Statistics #Python",
"Part 3 of 4. Against a comparable ordinary day, US births are 43.5% lower on Thanksgiving, 42.2% lower on Christmas Day and 6.2% lower on Friday the 13th. Valentine's Day is 4.9% higher. #DataVisualization #DataScience",
"Part 4 of 4. Christmas Day gap: 48% when it falls on a weekday, 22% on a weekend. Holiday terms cut error on held-out holidays from 35.5% to 7.9%. Counts alone cannot say why. "+LINK+" #DataScience"]
th=["Part 1 of 4. What does Christmas do to the birth rate? I took US births for every day from 2000 to 2014. An average day has 11,350 births and an average 25 December has 6,438, the lowest of any date in the calendar.",
"Part 2 of 4. A raw average mixes the holiday with the weekday and the season. So I modelled daily births with a weekly pattern for each year, a smooth seasonal curve and a separate term for each holiday, then resampled whole years to get 95% intervals.",
"Part 3 of 4. Compared with an ordinary day of the same kind, Thanksgiving has 43.5% fewer births and Christmas Day 42.2% fewer. Friday the 13th is 6.2% lower. Valentine's Day is the odd one out with 4.9% more.",
"Part 4 of 4. The Christmas gap is 48% when the day falls on a weekday and 22% on a weekend. The counts cannot say why, though planned deliveries being booked around holidays is the likely reason. Notebook: "+LINK]
json.dump({str(i+1):{"li":li[i],"x":x[i],"th":th[i],"ig":li[i]} for i in range(4)},open("posts.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
for i in range(4): print(i+1,"x",len(re.sub(r"github\.com\S+","x"*23,x[i])),"th",len(th[i]),"li",len(li[i]))
body=[re.sub(r"\n\n#.*$","",t,flags=re.S).split("\n\n",1)[1] for t in li]
body[3]=body[3].split("\n\nNotebook, README")[0]
parts=["## "+h+"\n\n"+b for h,b in zip(["Question and data","Method","The holiday dip","Results"],body)]
open("README.md","w",encoding="utf-8").write("# What does Christmas Day do to the number of births?\n\n"+"\n\n".join(parts)+"""

![holiday effects](figures/holiday_effects.png)

Tables: `holiday_effects.csv`, `christmas_by_year.csv`.

## Files

- `us_births_holidays.ipynb` notebook with equations and all outputs
- `build.py` builds the notebook, `cards.py` draws the cards, `posts.py` writes the post text
- `data/US_births_2000-2014_SSA.csv`
- `figures/`, `cards/`

Run: `python build.py`, then `python -m jupyter nbconvert --to notebook --execute --inplace us_births_holidays.ipynb`.

## Data

US Social Security Administration daily birth counts, compiled by FiveThirtyEight, CC BY 4.0: https://github.com/fivethirtyeight/data/tree/master/births
""")
