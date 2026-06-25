import requests
from config import BRIGHTDATA_API_KEY


class BrightDataClient:

    def __init__(self):
        self.api_key = BRIGHTDATA_API_KEY

        self.url = (
            "https://api.brightdata.com/datasets/v3/scrape"
            "?dataset_id=gd_l1vikit172lbv7bjuj0"
            "&include_errors=true"
        )

    def enrich(self, linkedin_url):

        if not linkedin_url:
            return {}

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = [
            {
                "url": linkedin_url
            }
        ]

        response = requests.post(
            self.url,
            headers=headers,
            json=payload
        )

        if response.status_code != 200:
            print("Bright Data Error:", response.text)
            return {}

        try:
            data = response.json()

            if isinstance(data, list) and len(data) > 0:
                return data[0]

            return {}

        except Exception:
            return {}