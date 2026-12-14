"""Optional refresh from the original Kaggle archives. No review text or reviewer IDs are retained."""
from pathlib import Path
import zipfile
import pandas as pd
from io import BytesIO
import requests
ROOT=Path(__file__).resolve().parent
def fetch(slug):
    response=requests.get('https://api.kaggle.com/v1/datasets/download/'+slug,timeout=120)
    response.raise_for_status()
    return zipfile.ZipFile(BytesIO(response.content))

def extract(city,review):
    df=pd.read_csv(city.open('zomato_dataset.csv'))
    df=df.loc[df.Location.eq('Hyderabad'),['Restaurant Name','Rating','Cuisine','Average Price','Average Delivery Time']].copy()
    df.columns=['name','rating','cuisines','rupees','minutes']
    df.insert(0,'listing',df.index+1)
    for key in ['rupees','minutes']:
        df[key]=df[key].str.extract(r'(\d+)',expand=False).astype(int)
    df.to_csv(ROOT/'listings.csv',index=False)
    r=pd.read_csv(review.open('Restaurant reviews.csv'),usecols=['Restaurant','Rating'])
    r['stars']=pd.to_numeric(r.Rating,errors='coerce')
    r['low']=r.stars.le(2)
    r['high']=r.stars.ge(4)
    groups=r.groupby('Restaurant').agg(sample=('stars','size'),rated=('stars','count'),mean=('stars','mean'),low=('low','sum'),high=('high','sum'))
    groups.index.name='name'
    groups.round(5).to_csv(ROOT/'reviews.csv')
if __name__=='__main__':
    extract(fetch('rrkcoder/zomato-data-40k-restaurants-of-indias-100-cities'),fetch('batjoker/zomato-restaurants-hyderabad'))
