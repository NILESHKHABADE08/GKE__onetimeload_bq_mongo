
from datetime import datetime, date

def convert_types(record):
    for key, value in record.items():
        if isinstance(value, date):
            record[key] = datetime.combine(value, datetime.min.time())
    return record

def chunk_data(data, size):
    for i in range(0, len(data), size):
        yield data[i:i + size]
