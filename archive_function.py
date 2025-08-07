import datetime
import json
from azure.cosmos import CosmosClient
from azure.storage.blob import BlobServiceClient

# Config
COSMOS_ENDPOINT = "your_cosmos_endpoint"
COSMOS_KEY = "your_cosmos_key"
DATABASE_NAME = "BillingDB"
CONTAINER_NAME = "Records"

BLOB_CONN_STR = "your_blob_connection_string"
BLOB_CONTAINER = "archived-records"

# Initialize clients
cosmos_client = CosmosClient(COSMOS_ENDPOINT, COSMOS_KEY)
blob_service_client = BlobServiceClient.from_connection_string(BLOB_CONN_STR)

def archive_old_records():
    container = cosmos_client.get_database_client(DATABASE_NAME).get_container_client(CONTAINER_NAME)
    blob_container = blob_service_client.get_container_client(BLOB_CONTAINER)

    cutoff_date = datetime.datetime.utcnow() - datetime.timedelta(days=90)
    query = f"SELECT * FROM c WHERE c.timestamp < '{cutoff_date.isoformat()}'"

    for item in container.query_items(query=query, enable_cross_partition_query=True):
        blob_name = f"{item['id']}.json"
        blob_container.upload_blob(blob_name, json.dumps(item), overwrite=True)
        container.delete_item(item, partition_key=item['id'])

if __name__ == "__main__":
    archive_old_records()