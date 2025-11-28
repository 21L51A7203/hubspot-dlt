import dlt
from services.data_source import hubspot_deals_source
from dotenv import load_dotenv
import os

load_dotenv()

pipeline = dlt.pipeline(
    pipeline_name=os.getenv("DLT_PIPELINE_NAME"),
    destination="postgres",
    dataset_name="hubspot_data"
)

api_key = os.getenv("HUBSPOT_API_KEY")

load_info = pipeline.run(hubspot_deals_source(api_key), table_name="deals")

print(load_info)
