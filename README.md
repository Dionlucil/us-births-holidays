# What does Christmas Day do to the number of births?

## Question and data

I took the daily count of births in the United States for every day from 2000 to 2014, from Social Security data compiled by FiveThirtyEight. That is 5,479 days and about 62 million births.

An average day has 11,350 births. An average 25 December has 6,438, the lowest of any date in the calendar. A raw average mixes the holiday with the weekday and the season, so the next step is to separate them.

## Method

I modelled the logarithm of daily births. Each year gets its own weekly pattern, the season is a sum of six pairs of sine and cosine terms, and each holiday gets an indicator variable. The holiday coefficient then compares that day with an ordinary day of the same year, weekday and season.

Days in the same year are related, so I got 95% intervals by resampling whole years 2,000 times. To check the model on data it had not seen, I held out whole calendar weeks.

## The holiday dip

Against a comparable ordinary day, Thanksgiving has 43.5% fewer births and Christmas Day 42.2% fewer. Labor Day, Memorial Day and New Year's Day come next. Friday the 13th is down 6.2%.

Valentine's Day goes the other way, with 4.9% more births than usual.

## Results

Christmas Day has 42.2% fewer births than expected (95% interval 35.6% to 47.2%). That single number hides a split. In the 11 years when it fell on a weekday the average gap was 48%, and in the 4 weekend years it was 22%, since weekends already have few births.

Adding holiday terms cut the error on held-out holidays from 35.5% to 7.9%.

Limits: US data, 2000 to 2014, and counts alone cannot say why. Planned inductions and caesareans being booked away from holidays is the likely reason, which I did not test.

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
