# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/unemployment.csv')))
g=lambda a,d,c='rate': next((x[c] for x in r if x['area_code']==a and x['date']==d),None)
print({a:g(a,'2026-10') for a in ['FI','ES','EL','FR','SE','EU27_2020','CZ','BG','PL']}, g('FI','2026-09'))
for a in ['EL','ES','EU27_2020']: print(a, max((float(x['rate']),x['date']) for x in r if x['area_code']==a and x['rate']))
print(min((float(x['rate']),x['date']) for x in r if x['area_code']=='EU27_2020' and x['rate']))
print(g('EU27_2020','2026-10','rate_under_25'), max((float(x['rate_under_25']),x['date']) for x in r if x['area_code']=='EU27_2020' and x['rate_under_25']), g('FI','2026-10','rate_under_25'), g('SE','2026-10','rate_under_25'))
print(max((float(x['rate']),x['date']) for x in r if x['area_code']=='FI' and x['date']>='2000'), len(r))
PY
```

Expected: Oct 2026: Finland 10.6, Spain 10.3, Greece 7.7, France 8.3, Sweden 8.2, EU 6.2, Czechia 3.0, Bulgaria 3.4, Poland 3.6 (Malta 3.4 in Sep, no Oct figure); Finland 11.0 in Sep 2026 (highest since 2000). Peaks: Greece 28.3 (2013-07), Spain 26.4 (2013-02), EU 11.7 (2013-05); EU low 5.8 (2024-10). EU under-25s 15.9 (Oct 2026), peak 25.5 (2013-02); Finland 26.3, Sweden 23.6 under-25s. Finland above Spain in 10 of the 12 months from Nov 2025 to Oct 2026. 13,477 rows.
