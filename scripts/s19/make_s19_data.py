# Session 19 data pack: small, clean tables for the visualization exercises (synthetic, Madrid-shaped).
import os, zipfile, numpy as np, pandas as pd
rng = np.random.default_rng(1919)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 's19_pack'); D = f'{OUT}/data'
os.makedirs(D, exist_ok=True)

# 1. Anscombe's quartet (long format)
x1=[10,8,13,9,11,14,6,4,12,7,5]; y1=[8.04,6.95,7.58,8.81,8.33,9.96,7.24,4.26,10.84,4.82,5.68]
y2=[9.14,8.14,8.74,8.77,9.26,8.10,6.13,3.10,9.13,7.26,4.74]; y3=[7.46,6.77,12.74,7.11,7.81,8.84,6.08,5.39,8.15,6.42,5.73]
x4=[8,8,8,8,8,8,8,19,8,8,8]; y4=[6.58,5.76,7.71,8.84,8.47,7.04,5.25,12.50,5.56,7.91,6.89]
rows=[]
for name,(x,y) in zip('I II III IV'.split(),[(x1,y1),(x1,y2),(x1,y3),(x4,y4)]):
    rows += [{'dataset':name,'x':a,'y':b} for a,b in zip(x,y)]
pd.DataFrame(rows).to_csv(f'{D}/anscombe.csv', index=False)

# 2. Accidents by district (21 districts of Madrid), with population and severity split
districts=['Centro','Arganzuela','Retiro','Salamanca','Chamartín','Tetuán','Chamberí','Fuencarral-El Pardo',
 'Moncloa-Aravaca','Latina','Carabanchel','Usera','Puente de Vallecas','Moratalaz','Ciudad Lineal','Hortaleza',
 'Villaverde','Villa de Vallecas','Vicálvaro','San Blas-Canillejas','Barajas']
pop=[134,153,118,147,146,159,140,245,120,236,257,141,236,94,217,187,148,112,73,161,50]  # thousands
base=np.array(pop)*rng.uniform(1.6,3.4,len(pop))
acc=pd.DataFrame({'district':districts,'population_k':pop,'accidents':base.round().astype(int)})
acc['rate_per_1000']=(acc['accidents']/acc['population_k']).round(2)
acc.to_csv(f'{D}/accidents_district.csv', index=False)
sev=[]
for d,a in zip(districts,acc['accidents']):
    g=int(a*rng.uniform(0.05,0.12)); m=int(a*rng.uniform(0.004,0.012))
    sev += [{'district':d,'severity':'slight','accidents':a-g-m},{'district':d,'severity':'serious','accidents':g},{'district':d,'severity':'fatal','accidents':m}]
pd.DataFrame(sev).to_csv(f'{D}/accidents_severity.csv', index=False)

# 3. Hourly traffic profile, weekday vs weekend
hrs=np.arange(24)
wd=900+1100*np.exp(-((hrs-8.5)/1.6)**2)+1000*np.exp(-((hrs-18.5)/2.0)**2)
we=600+500*np.exp(-((hrs-13)/3.0)**2)+450*np.exp(-((hrs-20)/2.5)**2)
tr=pd.DataFrame({'hour':list(hrs)*2,'day_type':['weekday']*24+['weekend']*24,
                 'intensity':np.concatenate([wd,we]).round()+rng.normal(0,25,48).round()})
tr.to_csv(f'{D}/traffic_hourly.csv', index=False)

# 4. Daily rain vs accidents, one year
days=pd.date_range('2025-01-01',periods=365)
rain=np.where(rng.random(365)<0.22, rng.exponential(6,365),0).round(1)
accd=(38+0.9*rain+rng.normal(0,6,365)).round().clip(10).astype(int)
daily=pd.DataFrame({'date':days,'rain_mm':rain,'accidents':accd,
                    'season':[('winter','spring','summer','autumn')[(d.month%12)//3] for d in days]})
daily.to_csv(f'{D}/rain_accidents_daily.csv', index=False)

# 5. Monthly traffic for the deviation / window exercises
months=pd.date_range('2025-01-01',periods=12,freq='MS')
mt=pd.DataFrame({'month':months,'intensity':(1200+180*np.sin((np.arange(12)-6)/12*2*np.pi)+rng.normal(0,30,12)).round()})
mt['deviation']=(mt['intensity']-mt['intensity'].mean()).round()
mt.to_csv(f'{D}/traffic_monthly.csv', index=False)

# 6. Asphalt stiffness samples (uncertainty exercise)
mix=[]
for name,m,s in [('A',6.1,1.2),('B',6.4,1.3),('C',6.3,0.4)]:
    mix += [{'mix':name,'stiffness_GPa':round(v,2)} for v in rng.normal(m,s,25)]
pd.DataFrame(mix).to_csv(f'{D}/asphalt_samples.csv', index=False)


# 7. Example responses for the in-class perception replication (replace with the class form export)
chan=[('position (common scale)',0.40,0.06),('position (unaligned)',0.40,0.09),('length',0.25,0.12),('angle',0.50,0.24),('area',0.25,0.31)]
resp=[]
for r in range(1,21):
    for c,true,err in chan:
        est=true*10**(rng.normal(0,err)*rng.choice([-1,1]))
        resp.append({'respondent':r,'channel':c,'true_ratio':true,'estimate':round(float(est),2)})
pd.DataFrame(resp).to_csv(f'{D}/class_perception_example.csv', index=False)

open(f'{OUT}/README.txt','w').write("""SESSION 19 DATA PACK (synthetic, Madrid-shaped)
anscombe.csv              four datasets with identical summary statistics (long format)
accidents_district.csv    21 districts: accidents, population (thousands), rate per 1000
accidents_severity.csv    the same accidents split by severity (long format)
traffic_hourly.csv        hourly intensity profile, weekday vs weekend
rain_accidents_daily.csv  365 days: rain (mm), accidents, season
traffic_monthly.csv       monthly intensity and deviation from the annual mean
asphalt_samples.csv       25 stiffness samples for three mixes (uncertainty exercise)
class_perception_example.csv  example answers to the in-class perception form (20 people, 5 channels)
Replace with real extracts from datos.madrid.es / AEMET keeping file and column names.
""")
with zipfile.ZipFile(os.path.join(os.path.dirname(OUT),'session19_data.zip'),'w',zipfile.ZIP_DEFLATED) as z:
    for root,_,files in os.walk(OUT):
        for fn in files:
            full=os.path.join(root,fn); z.write(full, os.path.relpath(full,OUT))
print('pack ready:', sorted(os.listdir(D)))
