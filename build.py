"""Rebuild the offline site and SQL extracts from the bundled Kaggle snapshot."""
from pathlib import Path
import json
import pandas as pd
import duckdb

ROOT = Path(__file__).resolve().parent

def clean():
    raw = pd.read_csv(ROOT/'data/zomato.csv', encoding='latin1')
    codes = pd.read_excel(ROOT/'data/Country-Code.xlsx')
    df = raw.merge(codes, how='left', validate='m:1', on='Country Code')
    df = df[['Restaurant ID','Restaurant Name','Country','City','Locality','Cuisines',
             'Average Cost for two','Price range','Aggregate rating','Votes',
             'Has Online delivery','Has Table booking','Longitude','Latitude']].copy()
    df.columns = 'id name country city locality cuisines cost tier rating votes delivery booking lon lat'.split()
    assert df.id.is_unique and df.country.notna().all()
    df.country = df.country.replace('Phillipines','Philippines')
    df.city = df.city.replace({'ÛÁstanbul':'İstanbul','Brasí_lia':'Brasília','Sí£o Paulo':'São Paulo'})
    df.cuisines = df.cuisines.fillna('Unknown')
    df.rating = df.rating.replace(0, float('nan'))
    for flag in ['delivery','booking']:
        df[flag] = df[flag].map({'Yes': True,'No':False})
        assert df[flag].notna().all()
    df.loc[(df.lon==0)&(df.lat==0),['lon','lat']] = float('nan')
    return df

def reports(df):
    db = duckdb.connect()
    db.register('restaurants', df)
    for block in (ROOT/'sql/analysis.sql').read_text(encoding='utf8').split('-- name: ')[1:]:
        name, sql = block.split('\n',1)
        yield name, db.execute(sql).df()
    db.close()

def build():
    df = clean()
    for name, table in reports(df):
        table.to_csv(ROOT/f'reports/{name}.csv',index=False)
        print(name, len(table), table.head(2).to_string(index=False))
    land = json.loads((ROOT/'data/land.geojson').read_text(encoding='utf8'))
    paths = ''.join('M'+' '.join(f'{x+180:.2f},{90-y:.2f}' for x,y in ring)+'Z'
                    for f in land['features'] for ring in f['geometry']['coordinates'])
    page = (ROOT/'template.html').read_text(encoding='utf8')
    page = page.replace('LAND_PATH',paths).replace('DATA_ROWS',df.to_json(orient='records', double_precision=6).replace('<',r'\u003c'))
    (ROOT/'global.html').write_text(page,encoding='utf8')

if __name__ == '__main__':
    build()
    from hyderabad.publish import publish
    publish()
