import streamlit
import pandas as pd
import plotly.express as px
from db.database import get_session
from db.models import AidsData

streamlit.title("AIDS Data")

#Query from database
session = get_session()
data=pd.read_sql_query(
    "SELECT * FROM aids_data",
    con=session.get_bind().connect()
)

#add filters
streamlit.sidebar.header("Filters")
indicator=streamlit.sidebar.selectbox("Select indicator", data['indicator'].unique())
year_range=streamlit.sidebar.slider("Year Range", 2010,2015, (2010,2015))

#filter data
filtered_data = data[
    (data['indicator'] == indicator) &
    (data['time_period'].between(year_range[0], year_range[1]))
]

#info
streamlit.sidebar.info("""
### AIDS - Acquired Immunodeficiency Syndrome

**What is it?**
- Viral infection caused by **HIV** (Human Immunodeficiency Virus)
- Weakens the immune system, leading to severe deficiency
- Can cause life-threatening opportunistic infections

**How is it transmitted?**
- Unprotected sexual contact
- Contaminated blood transfusions
- Mother to child (childbirth or breastfeeding)

**Treatment**
- **ART** (Antiretroviral Therapy)
- Helps manage infection and maintain immune function
- Has saved millions of lives globally
""")

#Display chart
fig = px.line(filtered_data, x='time_period', y='data_value', color= 'subgroup', title=f"{indicator}")
streamlit.plotly_chart(fig)

#Display table
streamlit.dataframe(filtered_data)