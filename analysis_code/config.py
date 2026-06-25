import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

print("Loading .env from:", ENV_FILE)

load_dotenv(dotenv_path=ENV_FILE, override=True)

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
APIFY_TOKEN = os.getenv("APIFY_TOKEN")
BRIGHTDATA_API_KEY = os.getenv("BRIGHTDATA_API_KEY")

print("GitHub Token :", "Loaded" if GITHUB_TOKEN else "Not Found")
print("Apify Token  :", "Loaded" if APIFY_TOKEN else "Not Found")

REPOSITORIES = [
    {"owner": "openai", "repo": "codex"},
    {"owner": "google-gemini", "repo": "gemini-cli"},
]

TOP_CONTRIBUTORS = 20
MAX_LINKEDIN_SEARCH = 5

OUTPUT_DATASET = "../output/dataset.csv"
OUTPUT_REPORT = "../output/report.md"