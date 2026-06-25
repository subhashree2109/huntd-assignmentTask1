from contributor_fetcher import ContributorFetcher
from classifier import ContributorClassifier
from metrics import Metrics
from export_dataset import DatasetExporter
from report_generator import ReportGenerator
from apify_search import ApifySearch
from bright_data import BrightDataClient
from config import REPOSITORIES, MAX_LINKEDIN_SEARCH


def main():

    fetcher = ContributorFetcher()
    classifier = ContributorClassifier()
    metrics = Metrics()
    exporter = DatasetExporter()
    report = ReportGenerator()

    search = ApifySearch()
    bright = BrightDataClient()

    all_contributors = []

    for repo in REPOSITORIES:

        owner = repo["owner"]
        repo_name = repo["repo"]

        print("=" * 70)
        print(f"Repository : {owner}/{repo_name}")
        print("=" * 70)

        contributors = fetcher.fetch(owner, repo_name)
        contributors = metrics.contribution_share(contributors)

        internal = 0
        external = 0

        print(
            f'{"Login":<25}'
            f'{"Type":<12}'
            f'{"Contributions":>15}'
            f'{"Share":>10}'
        )

        print("-" * 70)

        for index, contributor in enumerate(contributors):

            classification = classifier.classify(contributor, owner)

            contributor["classification"] = classification
            contributor["repository"] = f"{owner}/{repo_name}"

            # ----------------------------
            # LinkedIn Search (Apify)
            # ----------------------------

            linkedin_url = ""

            if index < MAX_LINKEDIN_SEARCH:

                print(f"\nSearching LinkedIn for {contributor['login']}...")

                try:
                    linkedin_url = search.search_linkedin(contributor)
                except Exception as e:
                    print("Apify Error:", e)

            contributor["linkedin_url"] = linkedin_url

            # ----------------------------
            # Bright Data Enrichment
            # ----------------------------

            contributor["job_title"] = ""
            contributor["company_name"] = ""
            contributor["location"] = ""

            if linkedin_url:

                try:

                    profile = bright.enrich(linkedin_url)

                    if profile:

                        contributor["job_title"] = profile.get(
                            "position", ""
                        )

                        contributor["company_name"] = profile.get(
                            "current_company", ""
                        )

                        contributor["location"] = profile.get(
                            "city", ""
                        )

                except Exception as e:

                    print("Bright Data Error:", e)

            if classification == "Internal":
                internal += 1
            else:
                external += 1

            all_contributors.append(contributor)

            print(
                f'{contributor["login"]:<25}'
                f'{classification:<12}'
                f'{contributor["contributions"]:>15}'
                f'{str(contributor["share"]) + "%":>10}'
            )

            if linkedin_url:
                print("LinkedIn :", linkedin_url)

        print("\nSummary")
        print("-" * 40)
        print(f"Internal Contributors : {internal}")
        print(f"External Contributors : {external}")
        print()

    exporter.export(all_contributors)

    report.generate()

    print("=" * 70)
    print("Dataset exported successfully!")
    print("Report generated successfully!")
    print("=" * 70)


if __name__ == "__main__":
    main()