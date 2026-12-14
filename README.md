# PlateScope | Hyderabad restaurant analysis

**[Open the Hyderabad dashboard](https://kantamani67.github.io/PlateScope-Hyderabad-Restaurant-Analysis/)** · [Global dashboard](https://kantamani67.github.io/PlateScope-Hyderabad-Restaurant-Analysis/global.html) · [Download the complete project](https://github.com/kantamani67/PlateScope-Hyderabad-Restaurant-Analysis/archive/refs/heads/main.zip)

**Where could you order lunch for ₹200 with a delivery estimate of 30 minutes or less?** Among 900 historical Hyderabad listings, 94 also meet a 4.0 rating threshold. Of these, 20 list biryani. The median delivery estimate across all listings is 41 minutes. These are historical estimates, not current offers or observed delivery times.

[Filtered listings](hyderabad/budget.csv) · [Cuisine results](hyderabad/cuisine.csv) · [SQL](hyderabad/analysis.sql) · [Business brief](reports/brief.md)

Open **index.html** in a browser. Select **Biryani** then **4+ stars · ≤ ₹200 · ≤ 30 min** to find the 20 matches. Change the filters, sort columns or export CSV. Reviews opens a separate dataset. Global dashboard keeps the original analysis accessible. Keep both HTML files together.

### Data sources and methodology

- [RRKCoder, Zomato India](https://www.kaggle.com/datasets/rrkcoder/zomato-data-40k-restaurants-of-indias-100-cities) · [Apache 2.0](hyderabad/LICENSE-2.0.txt) · 2023 archive. Filtered to Hyderabad, retained five attributes, added a source row key and converted rupees per person and estimated minutes to integers. The 900 listings include 865 distinct source names. The source lacks stable outlet identifiers, so repeated names remain separate. Cuisine tags overlap.
- [Chirag_ISB, Hyderabad restaurant reviews](https://www.kaggle.com/datasets/batjoker/zomato-restaurants-hyderabad) · CC0 · 2020 archive. Aggregated 10,000 review rows for 100 selected restaurants, excluding 39 missing or nonnumeric ratings from means. The project omits reviewer names and text. No restaurant-level join is assumed between these samples.
- The original global snapshot includes only 18 Hyderabad rows and prices for two. Keep it separate for meaningful comparisons.

Run `python build.py` and `python verify.py` using the setup below to regenerate both dashboards from bundled files. Optional `python hyderabad/extract.py` downloads the two Kaggle archives and refreshes Hyderabad inputs. Source versions may change. The original notebook and Streamlit reports focus on the global sample.

## Global dashboard


**Can we build a New Delhi collection for two people on ₹500?** The historical snapshot contains **59 outlets** with a listed cost for two of ₹500 or less, a rating of at least 4.0 and 100 or more votes. Raising the vote threshold to 200 leaves **41**. Verify current prices and group repeated brands before testing a collection.

[Shortlist](reports/shortlist.csv) · [Analysis notebook](notebooks/analysis.ipynb) · [SQL](sql/analysis.sql) · [Business brief](reports/brief.md)

![PlateScope overview showing the distribution of listings and ratings](reports/overview.png)

## Open the dashboard

Download the project, extract it and open **global.html** in a browser. Everything needed for the six interactive views is embedded. Select **Explorer → New Delhi picks** to reproduce the shortlist. Apply a search or vote threshold, then export the matching rows. Reset clears all filters. Explorer-specific inputs clear when switching pages.

To host on GitHub Pages, put the extracted files at the root of a repository, including index.html and global.html. In Settings → Pages, select deployment from the main branch and root directory. The static version works without a server-side Python environment. The separate Streamlit app explores the SQL reports.

## Reproduce the analysis

Use Python 3.12 from the project root. On Windows activate with `.venv\Scripts\activate`. On macOS or Linux use `source .venv/bin/activate` after the first command.

```sh
python -m venv .venv
# Activate the environment, then run
python -m pip install -r requirements.txt
python build.py
python verify.py
python -m jupyterlab notebooks/analysis.ipynb
# In another activated terminal
python -m streamlit run app.py
```

- **build.py** joins the country lookup to the CSV, fixes three city labels and the Philippines label, recodes unrated entries and drops zero-pair coordinates from mapping. It registers a pandas DataFrame as the DuckDB table `restaurants`.
- **sql/analysis.sql** supplies six named queries. Generated CSV reports are in **reports/**. The notebook interprets them and tests alternatives using pandas, Seaborn and Matplotlib.
- **template.html** contains the original browser UI and interactive calculations. Edit this file and rerun the build to regenerate **global.html**. The city markers show mean valid restaurant coordinates and scale logarithmically with listing count.
- **app.py** runs the companion Streamlit and Plotly report explorer.

## Data and attribution

[Zomato Restaurants Data by Shruti Mehta](https://www.kaggle.com/datasets/shrutimehta/zomato-restaurants-data) on Kaggle, listed as CC0. The bundled CSV and country workbook are original inputs. [Natural Earth 1:110m land](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson) provides public-domain map geometry. The [Tech With Prateek project](https://github.com/techwithprateek/data-analysts-projects-101/tree/main/01-zomato-restaurant-analysis) inspired the project brief. This implementation is independent and unaffiliated with Zomato.

The data is historical. Some names and cuisine labels contain source encoding errors. A restaurant listing is one ID, and a brand may have many outlets. Use local prices within a single country. Source currency labels can be inconsistent. No conversion is assumed.
