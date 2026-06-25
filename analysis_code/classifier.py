# analysis_code/classifier.py

class ContributorClassifier:

    def classify(self, contributor, owner):

        login = (contributor.get("login") or "").lower()
        company = (contributor.get("company") or "").lower()

        # OpenAI Repository
        if owner == "openai":

            if "-oai" in login:
                return "Internal"

            if "openai" in login:
                return "Internal"

            if "openai" in company:
                return "Internal"

        # Google Repository
        elif owner == "google-gemini":

            if "google" in company:
                return "Internal"

            if "alphabet" in company:
                return "Internal"

            if "google" in login:
                return "Internal"

            if "gemini" in login:
                return "Internal"

        return "External"