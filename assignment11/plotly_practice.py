import plotly.express as px
import plotly.data as pldata
df = pldata.wind(return_type='pandas')
print(df.head(10))
print(df.tail(10))

df['strength'] = df['strength'].str.replace(r'[-+].*', '', regex=True).astype(float)
print(df.dtypes)

fig = px.scatter(
    df,
    x='frequency',
    y='strength',
    color='direction',
    title='Wind Strength vs. Frequency by Direction',
)
fig.write_html('wind.html')