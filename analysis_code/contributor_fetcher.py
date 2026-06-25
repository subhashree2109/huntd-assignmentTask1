from github_graphql import GitHubClient

class ContributorFetcher:

    def __init__(self):
        self.client = GitHubClient()

    def fetch(self, owner, repo, limit=20):

        contributors = self.client.get_contributors(owner, repo)

        contributors = sorted(
            contributors,
            key=lambda x: x["contributions"],
            reverse=True
        )

        return contributors[:limit]