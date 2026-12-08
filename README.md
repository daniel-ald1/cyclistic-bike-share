# Cyclistic Bike-Share

## Business problem

Cyclistic's marketing team wants to convert more casual riders to annual memberships. This analysis compares 12 months of Chicago bike-share trips to identify when and where to test a membership offer and which ride patterns make the annual fee worth considering.

## Executive summary

- **Casual rides last longer.** The median casual ride was 10.73 minutes, compared with 8.50 minutes for members. Casual classic-bike rides averaged 39.8 minutes.
- **Casual riders account for a larger share in summer.** They took 41.2% of July rides and 18.0% of January rides.
- **Casual starts cluster along the lakefront.** Navy Pier led with 50,894 casual starts.

## Live dashboard

[Explore the Cyclistic dashboard on Tableau Public](https://public.tableau.com/app/profile/daniel.aldana3931/viz/CyclisticBike-Share-Capstone_17940065038050/CyclisticBike-Share-Capstone)

## Recommendations

1. Test a membership pitch at Navy Pier, Millennium Park, and the museum campus on summer weekends, when casual rides are more common.
2. Give casual classic-bike riders a way to compare what they spend on Single Rides with an annual membership. At standard rates, membership breaks even at 16 rides of 40 billed minutes each. Pair the comparison with a trial offer and let riders use their own annual ride frequency.
3. Follow up in September and October at the same lakefront stations to test whether riders who rode during the summer are still interested in joining.

## Ride analysis

Members take 64.42% of all rides (4,054,095) and casuals take 35.58% (2,239,247). The headline split hides very different habits, and every query below lives in sql/analysis.sql as Q1 to Q8.

The average casual ride lasts 20.14 minutes against 12.27 for members, and the medians agree at 10.73 versus 8.50. The gap holds in every single month, from 4.9 minutes in January to 9.5 in May.

On Saturdays casuals take 482,000 rides averaging 22.5 minutes, and on Sundays 363,000 rides averaging 23.3 minutes, while midweek they drop to about 260,000 rides a day. Member ride counts peak on Tuesdays with 661,000 rides, and member ride durations stay near 12 minutes all week. Member ride counts dip on Sundays.

July brought 869,000 rides with a 41.2% casual share, while January brought 138,000 rides with only an 18.0% casual share.

Casuals on classic bikes average 39.8 minutes a ride with a median of 15.7, far above members on classic bikes at 15.2 and far above anyone on e-bikes at 14.0 for casuals and 11.0 for members.

Casual trips cluster on the lakefront leisure corridor. The top casual start stations are Navy Pier with 50,894 rides, then DuSable Lake Shore Dr and Monroe, Michigan Ave and Oak, Millennium Park, the Shedd, Theater on the Lake, Dusable Harbor, the Field Museum, and the Adler.

## When does membership pay off?

At Divvy's standard rates, a 40-minute classic-bike ride costs $9 as a Single Ride. The $143.90 annual membership covers the first 45 minutes of each classic-bike ride. At 15 rides of 40 minutes, Single Rides total $135. At 16, they total $144 and membership costs $0.10 less.

| Billed minutes per ride | Annual rides to break even |
| --- | --- |
| 10 | 48 |
| 20 | 29 |
| 40 | 16 |
| 45 | 15 |

Run `python membership.py 10 20 40 45` to reproduce the table or pass your own billed durations. The calculator divides the annual fee by the per-ride savings and rounds up to a whole ride. For rides over 45 minutes it charges the member $0.20 per additional minute.

Each scenario assumes rides of equal length and the standard $1 unlock and $0.20 per billed minute. Prices were checked on December 8, 2026. The comparison covers classic bikes and excludes taxes, promotions, waived unlocks, and day passes. [Divvy pricing](https://divvybikes.com/pricing)

## Charts

I built three charts from the cleaned Parquet with `charts/make_charts.py`.

Monthly volume shows the seasonal swing. July has more rides and a larger casual share than January.

![Monthly rides, members vs casuals](charts/monthly_volume.png)

Weekday averages show the habit split. Casual durations spike on weekends while member durations stay flat near 12 minutes all week.

![Average ride length by weekday and rider type](charts/avg_duration_weekday.png)

Top casual stations show the geography. Navy Pier leads with 50,894 casual rides and the rest of the top 10 sits on the same lakefront corridor.

![Top 10 start stations for casual riders](charts/top_casual_stations.png)

## Data & methodology

This Google Data Analytics capstone uses public Divvy trip data to answer a fictional marketing brief.

### Data coverage

I worked with the public Divvy monthly trip files covering Nov 2025 to Oct 2026. Each month arrives as one zip holding one CSV, and all 12 files share the same 13 columns: ride id, bike type, timestamps, start and end station names and ids, coordinates, and rider type. I stored the raw zips under data_raw/ and kept a data dictionary with them. One quirk I found while loading: the January zip names its inner CSV 202501 while the trips inside are January 2026, so I verified the date range from the timestamps themselves. Two tiny spillovers cross the window edges, 128 trips starting Oct 31 and 194 ending Nov 1, and I kept both since they overlap the window.

### Cleaning and validation

I combined the 12 files with a Python and DuckDB pipeline in sql/build_clean.py and documented every rule in sql/cleaning.sql, so anyone can rerun the full build from the repo root. I started with 6,294,451 raw rows and finished with 6,293,342 clean rides after removing 1,109 rows: 35 duplicate ride ids, 29 rides with negative durations, and 1,045 depot, warehouse, or test station rides. I deliberately kept 5,148 rides over 24 hours and the 1.3 million rides with blank station names, which are mostly dockless e-bike trips with no fixed dock. Because a few very long rides pull averages upward, I report medians next to means everywhere it matters. The cleaned table lives in data_clean/trips_clean/ as partitioned Parquet.

## Limitations and next steps

Trip records show where and when people ride. The analysis leaves rider intent, individual annual frequency, and willingness to buy a membership open. I would compare mixed-duration rides and day passes, check the station clusters on a map, and join weather data to assess how temperature and the calendar relate to the summer spike.
