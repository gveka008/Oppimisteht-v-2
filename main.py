import pandas as pd
from db.models import Base, AidsData
from db.database import engine, get_session
from data.data_cleaning import clean_data
from data.data_transformation import transform_data


def load_data(file_path):
    df = pd.read_csv(file_path)
    return df

def save_to_database(data):
    Base.metadata.create_all(engine)
    session = get_session()
    session.query(AidsData).delete()

    for _, row in data.iterrows():
        aids_record = AidsData(
            indicator=row['indicator'],
            unit=row['unit'],
            subgroup=row['subgroup'],
            time_period=int(row['time_period']),
            data_value=float(row['data_value'])
        )
        session.add(aids_record)

    session.commit()
    session.close()
    print(f"Saved {len(data)} records to database!")

if __name__ == "__main__":
    data = load_data("data/Aids Data.csv")
    print("Data loaded!")
    print(f"Shape: {data.shape}")
    print(data.head())

    cleaned_data = clean_data(data)

    save_to_database(cleaned_data)

    df_totals, df_growth, df_trends = transform_data(cleaned_data)

    print("\nTotals by Year")
    print(df_totals)

    print("\nGrowth Rates")
    print(df_growth[['indicator', 'subgroup', 'time_period', 'growth_rate']].head(10))

    print("\nTrends")
    print(df_trends)
