"""Companion Streamlit app for inspecting the SQL results."""
import streamlit as st
import plotly.express as px
from build import clean, reports

st.set_page_config(page_title='PlateScope | SQL', layout='wide')

@st.cache_data
def load():
    return dict(reports(clean()))

tables = load()
st.title('PlateScope · SQL explorer')
st.caption('Historical Zomato snapshot | Zero ratings excluded from means')
overview = tables['overview'].iloc[0]
for col, key in zip(st.columns(4), ['listings','cities','rated','mean_rating']):
    col.metric(key.replace('_',' ').title(),f'{overview[key]:,.2f}' if key=='mean_rating' else f'{overview[key]:,.0f}')
view = st.sidebar.radio('Report', ['Markets','Cuisines','Price','Services','Shortlist'])
d = tables[view.lower()]
if view == 'Markets':
    country = st.selectbox('Country',d.country.unique())
    d = d[d.country==country]
    chart = px.bar(d.head(15),x='city',y='listings',title='Largest city samples',hover_data=['rated','mean_rating'])
elif view == 'Cuisines':
    minimum = st.slider('Minimum rated listings',1,500,20)
    d = d[(d.rated>=minimum)&(d.cuisine!='Unknown')]
    chart = px.scatter(d,x='listings',y='mean_rating',size='rated',hover_name='cuisine',title='Listing frequency and rating',log_x=True)
elif view in ('Price','Services'):
    cities = sorted(d.city.unique())
    city = st.selectbox('City', cities,index=cities.index('New Delhi'))
    d = d[d.city==city].copy()
    if view=='Price':
        chart = px.bar(d,x='tier',y='mean_rating',hover_data=['rated','high_pct'],title='Mean rating by local tier',range_y=[0,5])
    else:
        d['service'] = ['Delivery + booking' if a and b else 'Delivery only' if a else 'Booking only' if b else 'Neither' for a,b in zip(d.delivery,d.booking)]
        chart = px.bar(d,x='service',y='listings',hover_data=['mean_rating','rated'],title='Service combinations')
else:
    chart = px.scatter(d,x='cost',y='rating',size='votes',hover_name='name',hover_data=['locality'],title='New Delhi · ₹500 or less for two · 4+ rating · 100+ votes')
    chart.update_xaxes(title='Cost for two (INR)')
st.plotly_chart(chart,width='stretch')
st.dataframe(d,hide_index=True)
st.download_button('Download report',d.to_csv(index=False),view+'.csv','text/csv')

st.divider()
st.markdown('GitHub · [@kantamani67](https://github.com/kantamani67)')
