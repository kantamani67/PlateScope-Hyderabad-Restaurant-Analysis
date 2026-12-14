from pathlib import Path
import pandas as pd
import duckdb

HERE=Path(__file__).resolve().parent
def publish():
    listings=pd.read_csv(HERE/'listings.csv')
    reviews=pd.read_csv(HERE/'reviews.csv')
    db=duckdb.connect()
    db.register('listings',listings)
    for block in (HERE/'analysis.sql').read_text().split('-- name: ')[1:]:
        name,sql=block.split('\n',1)
        db.execute(sql).df().to_csv(HERE/(name+'.csv'), index=False)
    db.close()
    global_template=(HERE.parent/'template.html').read_text(encoding='utf8')
    common=global_template.split('</style>')[0].replace('Zomato restaurant analysis','Hyderabad restaurant analysis')
    page=common+(HERE/'dashboard.html').read_text(encoding='utf8')
    for key,data in [('HYD_DATA',listings),('REVIEW_DATA',reviews)]:
        page=page.replace(key,data.to_json(orient='records').replace('<',r'\u003c'))
    (HERE.parent/'index.html').write_text(page,encoding='utf8')
