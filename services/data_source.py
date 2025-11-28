from services.hubspot_api_service import HubSpotAPIService

def hubspot_deals_source(api_key):
    service = HubSpotAPIService(api_key)

    after = None

    while True:
        data = service.fetch_deals(after=after)
        deals = data.get("results", [])

        for deal in deals:
            yield {
                "id": deal["id"],
                **deal["properties"]
            }

        if "paging" in data and "next" in data["paging"]:
            after = data["paging"]["next"]["after"]
        else:
            break
