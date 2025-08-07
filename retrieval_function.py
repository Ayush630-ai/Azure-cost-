import json
from azure.storage.blob import BlobServiceClient

BLOB_CONN_STR = "your_blob_connection_string"
BLOB_CONTAINER = "archived-records"

def get_archived_record(record_id):
    blob_service = BlobServiceClient.from_connection_string(BLOB_CONN_STR)
    blob_client = blob_service.get_blob_client(container=BLOB_CONTAINER, blob=f"{record_id}.json")

    try:
        blob_data = blob_client.download_blob().readall()
        return json.loads(blob_data)
    except Exception as e:
        return {"error": f"Record not found: {str(e)}"}