from github import Github
from config import GITHUB_TOKEN


class GitHubClient:

    def __init__(self):
        if not GITHUB_TOKEN:
            raise Exception("GitHub token not found.")

        self.github = Github(GITHUB_TOKEN)

    def get_repo(self, owner, repo):
        return self.github.get_repo(f"{owner}/{repo}")

    def get_contributors(self, owner, repo):
        repository = self.get_repo(owner, repo)

        contributors = []

        count = 0

        for contributor in repository.get_contributors():

            contributors.append({
                "login": contributor.login,
                "id": contributor.id,
                "name": contributor.name,
                "company": contributor.company,
                "contributions": contributor.contributions,
                "profile": contributor.html_url
            })

            count += 1

            if count == 20:
                break

        return contributors