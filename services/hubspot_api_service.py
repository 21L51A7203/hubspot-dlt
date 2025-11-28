import requests
import os

class HubSpotAPIService:
    BASE_URL = "https://api.hubapi.com/crm/v3/objects/deals"

    def __init__(self, api_key):
        self.api_key = api_key

    def fetch_deals(self, limit=100, after=None):
        """Fetch paginated deals from HubSpot"""
        params = {
            "limit": limit,
            "properties": "dealname,amount,dealstage,createdate"
        }
        if after:
            params["after"] = after

        headers = {"Authorization": f"Bearer {self.api_key}"}

        response = requests.get(self.BASE_URL, headers=headers, params=params)

        if response.status_code != 200:
            raise Exception(f"Error fetching deals: {response.text}")

        return response.json()
