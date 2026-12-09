import pandas as pd

def clean_data(df):
    df.columns = df.columns.str.lower().str.replace(' ', '_')

    df = df.dropna()
    df = df.drop_duplicates()

    return df

