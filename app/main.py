
import logging
from bq_client import fetch_data
from mongo_client import get_mongo_collection
from utils import convert_types, chunk_data
from config import BATCH_SIZE

logging.basicConfig(level=logging.INFO)

def run():
    logging.info("Job started")

    try:
        data = fetch_data()
        collection = get_mongo_collection()

        total = 0

        for batch in chunk_data(data, BATCH_SIZE):
            processed_batch = [convert_types(record) for record in batch]

            operations = []
            for record in processed_batch:
                operations.append({
                    "replaceOne": {
                        "filter": {"_id": record.get("id")},
                        "replacement": record,
                        "upsert": True
                    }
                })

            if operations:
                collection.bulk_write(operations)

            total += len(batch)
            logging.info(f"Processed {total} records")

        logging.info("Job completed successfully")

    except Exception as e:
        logging.error(f"Job failed: {e}")
        raise

if __name__ == "__main__":
    run()
