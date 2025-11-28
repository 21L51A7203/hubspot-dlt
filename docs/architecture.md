# System Architecture

HubSpot → API Service → Data Source → DLT Pipeline → PostgreSQL

1. hubspot_api_service.py handles API calls, pagination, errors.
2. data_source.py yields normalized deal records.
3. main.py runs the DLT pipeline.
4. Data is stored in hubspot_data.deals table in PostgreSQL.
