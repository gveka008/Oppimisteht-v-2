import pandas as pd
from scipy import stats

def calculate_totals_by_year(df):
    totals = df.groupby('time_period')['data_value'].sum().reset_index()
    totals.columns = ['year', 'total_value']
    return totals

def calculate_growth_rate(df):
    df = df.sort_values(['indicator', 'subgroup', 'time_period'])
    df['growth_rate'] = df.groupby(['indicator', 'subgroup'])['data_value'].pct_change() * 100
    return df

def calculate_trends(df):
    trends = []
    for (indicator, subgroup), group in df.groupby(['indicator', 'subgroup']):
        if len(group) > 1:
            x = group['time_period'].values
            y = group['data_value'].values
            slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
            trends.append({
                'indicator': indicator,
                'subgroup': subgroup,
                'slope': slope,
                'r_squared': r_value ** 2
            })
    return pd.DataFrame(trends)

def transform_data(df):
    df_totals = calculate_totals_by_year(df)
    df_growth = calculate_growth_rate(df)
    df_trends = calculate_trends(df)

    return df_totals, df_growth, df_trends
