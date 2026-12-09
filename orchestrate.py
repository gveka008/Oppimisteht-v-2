from dagster import job, op
from main import load_data, clean_data, save_to_database, transform_data

@op
def load_step():
    return load_data("data/Aids Data.csv")
@op
def clean_step(data):
    return clean_data(data)
@op
def save_step(data):
    return save_to_database(data)
@op
def transform_step(data):
    return transform_data(data)
@job
def aids_pipeline():
    data = load_step()
    cleaned_data = clean_step(data)
    save_step(transformed_data)
    transformed_data = transform_step(cleaned_data)

if __name__=="__main__":
    aids_pipeline.execute_in_progress()