The EU's unemployment rate was 6.2% in October 2026, close to its low of 5.8% in October 2024. Finland has the highest rate of any EU country, over 10%, just ahead of Spain, and Czechia the lowest, 3%. Greece's has fallen from 28% in July 2013 to under 8%. This dataset gives Eurostat's monthly seasonally adjusted unemployment rates, for all ages and for under-25s, for the 27 EU countries, the EU and euro area, Iceland, Norway, Switzerland, Bosnia and Herzegovina, North Macedonia and Türkiye; series start between 1983 and 2021.

Updated monthly, within about a week of Eurostat's release early in each month (see Upkeep).

## What stands out

- **Finland overtook Spain.** Finland's rate rose to 11.0% in September 2026, its highest since at least 2000, and has been above Spain's in most months since November 2025. Spain's had been the EU's highest or second highest for most of the past 15 years.
- **Greece's long recovery.** Greek unemployment peaked at 28.3% in July 2013 and Spain's at 26.4% in February 2013. Greece is now at 7.7%, below France (8.3%) and Sweden (8.2%).
- **The EU near its low.** EU unemployment peaked at 11.7% in early 2013 and fell to 5.8% in October 2024; it is 6.2% now. Unemployment among under-25s is 15.9%, down from 25.5% in February 2013. Among the countries with October figures, Finland (26.3%) and Sweden (23.6%) have the highest youth rates.
- **Lowest in Czechia.** Czechia (3.0%), Bulgaria (3.4%) and Poland (3.6%) have the lowest rates in October. Malta's latest figure, for September, is 3.4%.

## Data

### data/unemployment.csv

One row per area and month (13,477 rows): `date` (YYYY-MM), `area_code`, `area`, `rate` (unemployment rate, ages 15-74, % of the labour force), `rate_under_25` (under-25s) and Eurostat's flags for each (`rate_flag`, `rate_under_25_flag`: p provisional, b break in series, d definition differs, u low reliability, e estimated). All rates are seasonally adjusted. Series start in different years (Sweden, France and Italy 1983; the EU-27 and euro area 2000; Bosnia and Herzegovina 2021). Areas: the 27 EU countries, the EU-27 and euro area (21 countries), Iceland, Norway, Switzerland, Bosnia and Herzegovina, North Macedonia and Türkiye. Eurostat also publishes the United Kingdom, the United States and Japan, but its reuse permission does not cover them, so they are left out.

### data/eu-selected.csv

The EU-27, Greece, Spain, Finland and Germany from January 2000 (1,611 rows), same columns; the chart's input.

## Caveats

- **Recent months get revised.** The latest months are often provisional and some countries publish later than others, so the latest month differs by country.
- **Partly modelled.** Some countries survey unemployment quarterly; Eurostat derives their monthly figures, especially for under-25s, from models or moving averages.

## Source and licence

Source: Eurostat, "Unemployment by sex and age - monthly data" (une_rt_m), seasonally adjusted, https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table, retrieved 23 December 2026. [`archive/`](https://github.com/datasets/eu-unemployment-monthly/tree/main/archive) holds the SDMX-CSV as downloaded and `sources.json` (URL, size, sha256, date).

Licence: Creative Commons Attribution 4.0 under Eurostat's reuse policy (Commission Decision 2011/833/EU; https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Credit: Eurostat. The data were filtered and reshaped by DataHub; Eurostat is not responsible for these changes or for interpretations of the data.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the table on the 9th and 23rd of each month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if the columns change, an area or flag is unknown, or a rate falls outside 0-100. To refresh by hand, run [`scripts/fetch.py`](https://github.com/datasets/eu-unemployment-monthly/tree/main/scripts) and then `scripts/build.py` with Python 3 (standard library only).
