"""Cross-check the bundled snapshot and its published figures."""
from build import ROOT, clean, reports
import pandas as pd

d = clean()
q = dict(reports(d))
assert len(d)==9551 and d.id.nunique()==9551
assert d.rating.isna().sum()==2148 and d.delivery.sum()==2451
assert d.country.nunique()==15 and d.city.nunique()==141
eligible = d[(d.city=='New Delhi') & (d.rating>=4) & d.cost.between(1,500)]
assert len(eligible[eligible.votes>=200])==41
assert len(q['shortlist'])==59
assert set(q['shortlist'].id)==set(eligible[eligible.votes>=100].id)
assert q['price'].query("city=='New Delhi'").highly_rated.sum()==328
for key, table in q.items():
    pd.testing.assert_frame_equal(table,pd.read_csv(ROOT/f'reports/{key}.csv'),check_dtype=False)
html = (ROOT/'global.html').read_text(encoding='utf8')
assert 'DATA_ROWS' not in html and 'LAND_PATH' not in html
print('All snapshot checks passed.')

h=ROOT/'hyderabad'
listing=pd.read_csv(h/'listings.csv')
budget=pd.read_csv(h/'budget.csv')
reviews=pd.read_csv(h/'reviews.csv')
assert len(listing)==900 and listing.name.nunique()==865
assert listing.listing.is_unique
assert len(budget)==94 and set(budget.listing)==set(listing.query('rupees<=200 and minutes<=30 and rating>=4').listing)
assert budget.cuisines.str.split(', ').apply(lambda a:'Biryani' in a).sum()==20
assert len(reviews)==100 and reviews.rated.sum()==9961 and reviews['sample'].sum()==10000
assert set(reviews.columns)=={'name','rated','sample','mean','high','low'}
assert 'HYD_DATA' not in (ROOT/'index.html').read_text(encoding='utf8')
print('Hyderabad checks passed.')
