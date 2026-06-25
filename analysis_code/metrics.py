class Metrics:

    def contribution_share(self, contributors):

        total = sum(c["contributions"] for c in contributors)

        if total == 0:
            return contributors

        for contributor in contributors:
            contributor["share"] = round(
                contributor["contributions"] * 100 / total,
                2
            )

        return contributors