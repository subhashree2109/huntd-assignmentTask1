from apify_client import ApifyClient
from config import APIFY_TOKEN


class ApifySearch:

    def __init__(self):
        if not APIFY_TOKEN:
            raise Exception("APIFY_TOKEN not found!")

        self.client = ApifyClient(APIFY_TOKEN)

    def search_linkedin(self, contributor):

        name = contributor.get("name") or contributor.get("login")
        company = contributor.get("company") or ""

        query = f"{name} {company} LinkedIn"

        print(f"Searching: {query}")

        run_input = {
            "queries": query,
            "maxPagesPerQuery": 1,
            "resultsPerPage": 5
        }

        run = self.client.actor(
            "apify/google-search-scraper"
        ).call(run_input=run_input)

        # Get dataset id (works with latest Apify client)
        try:
            dataset_id = run.default_dataset_id
        except AttributeError:
            dataset_id = run.model_dump()["defaultDatasetId"]

        dataset = self.client.dataset(dataset_id)

        for item in dataset.iterate_items():

            organic_results = item.get("organicResults", [])

            for result in organic_results:

                url = result.get("url", "")

                if "linkedin.com/in/" in url:
                    print("Found:", url)
                    return url

        print("No LinkedIn profile found.")
        return ""