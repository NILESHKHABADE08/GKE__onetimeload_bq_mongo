
from google.cloud import bigquery
from config import PROJECT_ID, DATASET, TABLE

def fetch_data():
    client = bigquery.Client(project=PROJECT_ID)

    query = f'''
        SELECT *
        FROM `{PROJECT_ID}.{DATASET}.{TABLE}`
    '''

    query_job = client.query(query)
    results = query_job.result()

    return [dict(row) for row in results]
