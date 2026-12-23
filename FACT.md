# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'EOF'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n))); F=lambda x:float(x) if x else None
R=L('countries.csv'); C={(r['country'],int(r['year'])):r for r in R}; W={int(r['year']):r for r in L('regions.csv') if r['region']=='World'}; S=L('summary.csv')
Y=sorted(W); a,z=Y[0],Y[-1]; w=lambda y,k:F(W[y][k]); g=lambda c,y,k='eggs_tonnes':F(C[c,y][k]) if (c,y) in C else None
CN,IN,US,ID,MX='China, mainland','India','United States of America','Indonesia','Mexico'; N,P,K='hen_eggs_thousands','hen_eggs_per_person','hen_eggs_kg_per_person'
print(len(S),'countries and territories',a,z,'; former states',sorted({r['country'] for r in R if r['type']!='country'}))
print('world hen eggs, billion',[round(w(y,N)/1e6,1) for y in (a,z)],'times',round(w(z,N)/w(a,N),2),'; population times',round((w(z,N)/w(z,P))/(w(a,N)/w(a,P)),2),'; per person',[w(y,P) for y in (a,z)],'kg',[w(y,K) for y in (a,2016,2017,z)])
for c in (CN,US,IN,ID,MX): print(c,z,'million tonnes',round(g(c,z)/1e6,2),'share %',g(c,z,'share_of_world_percent'),'per person',g(c,z,P),'kg',g(c,z,K),';',a,round(g(c,a)/1e6,2),g(c,a,'share_of_world_percent'),'%')
print('China share of the number of hen eggs, %',round(100*g(CN,z,N)/w(z,N),1)); print('China / US',round(g(CN,z)/g(US,z),2),'by weight,',round(g(CN,z,N)/g(US,z,N),2),'by number;',a,round(g(CN,a)/g(US,a),2),'; India ten years times',round(g(IN,z)/g(IN,z-10),2))
print('largest producer',[(y,l) for y,l,p in ((y,max((g(c,y) or 0,c) for c,q in C if q==y)[1],max((g(c,y-1) or 0,c) for c,q in C if q==y-1)[1] if y>a else '') for y in Y) if l!=p])
for k in ('eggs_tonnes',N): print('India ahead of US,',k,[y for y in Y if g(IN,y,k)>g(US,y,k)])
print('ten largest, kg and number per person',[(r['country'],F(r[K]),F(r[P])) for r in S[:10]])
gone={}
for r in S:
    if not r['eggs_tonnes']: gone.setdefault(r['last_year_with_figure'],[]).append(r['country']+('' if r[N] else ' (no number either)'))
print('no',z,'weight, by last year with one',dict(sorted(gone.items())))
tot=lambda y:sum(g(c,y) or 0 for c,q in C if q==y); print('countries add up to, % of world',{y:round(100*tot(y)/w(y,'eggs_tonnes'),2) for y in range(2016,z+1)})
print('Indonesia',{y:(g(ID,y),g(ID,y,'eggs_per_hen')) for y in (2015,2016,2017,2018)},'hen eggs times 2016-17',round(g(ID,2017,'hen_eggs_tonnes')/g(ID,2016,'hen_eggs_tonnes'),2),'all eggs',round(g(ID,2017)/g(ID,2016),2))
print('China eggs per hen',{y:g(CN,y,'eggs_per_hen') for y in range(2014,z+1)},'g per egg',{round(1e3*g(CN,y,'hen_eggs_tonnes')/g(CN,y,N),1) for y in range(2017,z+1)})
print('world number, billion',{y:round(w(y,N)/1e6) for y in (1990,1991,1992)},'; USSR 1991 number',repr(C['USSR',1991][N]),'weight',C['USSR',1991]['eggs_tonnes'])
H='hen_eggs_tonnes'; pop=w(2017,H)/w(2017,K); print('2017 rise in world kg per person',round(w(2017,K)-w(2016,K),2),'of which Indonesia',round((g(ID,2017,H)-g(ID,2016,H))/pop,2))
print('Indonesia ahead of US by weight',[y for y in Y if g(ID,y)>g(US,y)],'; g per egg',{c:round(1e3*g(c,z,H)/g(c,z,N),1) for c in (MX,ID)})
EOF
```

Printed on 23 December 2026:

```
197 countries and territories 1961 2024 ; former states ['Belgium-Luxembourg', 'Czechoslovakia', 'Ethiopia PDR', 'Serbia and Montenegro', 'Sudan (former)', 'USSR', 'Yugoslav SFR']
world hen eggs, billion [269.1, 1775.3] times 6.6 ; population times 2.66 ; per person [87.81, 217.51] kg [4.693, 9.887, 10.349, 11.479]
China, mainland 2024 million tonnes 35.88 share % 35.88 per person 434.81 kg 21.741 ; 1961 1.5 9.93 %
United States of America 2024 million tonnes 6.47 share % 6.47 per person 314.15 kg 18.728 ; 1961 3.7 24.47 %
India 2024 million tonnes 8.1 share % 8.1 per person 101.53 kg 5.584 ; 1961 0.17 1.13 %
Indonesia 2024 million tonnes 6.85 share % 6.85 per person 515.75 kg 23.209 ; 1961 0.06 0.37 %
Mexico 2024 million tonnes 3.27 share % 3.27 per person 471.49 kg 24.989 ; 1961 0.14 0.93 %
China share of the number of hen eggs, % 34.8
China / US 5.55 by weight, 5.69 by number; 1961 0.41 ; India ten years times 1.97
largest producer [(1961, 'United States of America'), (1983, 'USSR'), (1984, 'China, mainland')]
India ahead of US, eggs_tonnes [2020, 2021, 2022, 2023, 2024]
India ahead of US, hen_eggs_thousands [2019, 2020, 2021, 2022, 2023, 2024]
ten largest, kg and number per person [('China, mainland', 21.741, 434.81), ('India', 5.584, 101.53), ('Indonesia', 23.209, 515.75), ('United States of America', 18.728, 314.15), ('Brazil', 17.453, 306.2), ('Mexico', 24.989, 471.49), ('Russian Federation', 17.925, 320.1), ('Japan', 20.045, 334.09), ('Türkiye', 15.115, 241.84), ('Bangladesh', 5.46, 95.79)]
no 2024 weight, by last year with one {'2006': ['French Guiana (no number either)', 'Guadeloupe (no number either)', 'Martinique (no number either)', 'Réunion (no number either)'], '2017': ['Belgium', 'Bulgaria', 'Croatia', 'France (no number either)', 'Greece (no number either)', 'Hungary', 'Ireland', 'Latvia', 'Netherlands (Kingdom of the) (no number either)', 'Poland'], '2019': ['Cyprus (no number either)', 'Czechia', 'Lithuania', 'Malta (no number either)', 'Romania', 'Slovakia', 'Slovenia'], '2022': ['Palestine (no number either)'], '2023': ['Austria (no number either)', 'Italy (no number either)', 'Nicaragua (no number either)']}
countries add up to, % of world {2016: 100.0, 2017: 100.0, 2018: 96.94, 2019: 97.11, 2020: 96.67, 2021: 96.65, 2022: 96.5, 2023: 96.41, 2024: 95.65}
Indonesia {2015: (1704879.0, 197.0), 2016: (1834514.0, 205.0), 2017: (4995639.0, 398.0), 2018: (5055586.0, 398.0)} hen eggs times 2016-17 3.12 all eggs 2.72
China eggs per hen {2014: 167.0, 2015: 161.0, 2016: 155.0, 2017: 184.0, 2018: 184.0, 2019: 184.0, 2020: 184.0, 2021: 184.0, 2022: 184.0, 2023: 184.0, 2024: 184.0} g per egg {50.0}
world number, billion {1990: 649, 1991: 581, 1992: 672} ; USSR 1991 number '' weight 4534800
2017 rise in world kg per person 0.46 of which Indonesia 0.41
Indonesia ahead of US by weight [2023, 2024] ; g per egg {'Mexico': 53.0, 'Indonesia': 45.0}
```

- World population in FAO's file matches the UN's own World Population Prospects 2024 file (medium variant): 3,064.9 million in 1961, 8,162.0 million in 2024 (checked 23 December 2026). The 2024 figure is a UN projection.
- India's government publishes egg numbers that match FAO's: 122.0 billion in 2020-21 and 142.8 billion in 2023-24 ([Basic Animal Husbandry Statistics 2025](https://dahd.gov.in/sites/default/files/2025-11/BAHS2025Brochure.pdf), seen in search results only).
- FAO's update date (31 December 2025) is in its [list of datasets](https://bulks-faostat.fao.org/production/datasets_E.json), code QCL.
