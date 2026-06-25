# GitHub Contributor Analysis & LinkedIn Enrichment

## Overview

This project analyzes contributors from popular open-source GitHub repositories, classifies them as Internal or External contributors, calculates their contribution share, searches for their LinkedIn profiles, enriches profile information using Bright Data, and exports the results into a CSV dataset along with a summary report.

The project demonstrates the integration of multiple APIs including GitHub, Apify, and Bright Data to build an automated contributor intelligence pipeline.

---

## Features

- Fetch contributors from GitHub repositories
- Retrieve contributor details
- Classify contributors as Internal or External
- Calculate contribution percentage
- Search LinkedIn profiles using Apify Google Search
- Enrich LinkedIn profiles using Bright Data
- Export complete dataset to CSV
- Generate Markdown analysis report

---

## Technologies Used

- Python 3.11
- GitHub API (PyGithub)
- Apify Google Search Scraper
- Bright Data Web Scraper API
- Pandas
- Requests
- Python Dotenv

---

## Project Structure

```
huntd-Assignment/
│
├── .env
├── requirements.txt
├── README.md
│
├── analysis_code/
│   ├── main.py
│   ├── config.py
│   ├── github_graphql.py
│   ├── contributor_fetcher.py
│   ├── classifier.py
│   ├── metrics.py
│   ├── apify_search.py
│   ├── bright_data.py
│   ├── export_dataset.py
│   └── report_generator.py
│
├── output/
│   ├── dataset.csv
│   └── report.md
│
└── venv/
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd huntd-Assignment
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
GITHUB_TOKEN=your_github_token

APIFY_TOKEN=your_apify_token

BRIGHTDATA_API_KEY=your_brightdata_api_key
```

---

## Configuration

Update the repositories inside `config.py`

Example

```python
REPOSITORIES = [
    {
        "owner": "openai",
        "repo": "codex"
    },
    {
        "owner": "google-gemini",
        "repo": "gemini-cli"
    }
]
```

---

## Run the Project

```bash
cd analysis_code

python main.py
```

---

## Output

The program generates:

### Dataset

```
output/dataset.csv
```

Contains

- Repository
- GitHub Login
- Name
- Classification
- Contributions
- Contribution Share
- Company
- LinkedIn URL
- Job Title
- Company Name
- Location

### Report

```
output/report.md
```

Contains

- Total contributors
- Internal contributors
- External contributors
- Top contributors
- Summary statistics

---

## APIs Used

### GitHub API

Used for

- Repository details
- Contributor information
- Contribution counts

### Apify

Used for

- Searching LinkedIn profile URLs

### Bright Data

Used for

- LinkedIn profile enrichment
- Current position
- Company
- Location

---

## Workflow

```
GitHub Repository
        │
        ▼
Fetch Contributors
        │
        ▼
Classify Contributors
        │
        ▼
Calculate Contribution Share
        │
        ▼
Search LinkedIn (Apify)
        │
        ▼
Bright Data Enrichment
        │
        ▼
Export CSV
        │
        ▼
Generate Report
```

---

## Example Output

```
Repository : openai/codex

Login                    Type          Contributions     Share

jif-oai                  Internal              1149      20.31%
bolinfest                External              996       17.61%
aibrahim-oai             Internal              581       10.27%

Summary

Internal Contributors : 17

External Contributors : 3
```

---

## Future Improvements

- Parallel API requests
- Better LinkedIn profile matching
- Support for more repositories
- Interactive dashboard
- Contributor trend visualization
- AI-based contributor classification

---

## Author

Subhashree Satpathy

B.Tech Computer Science Engineering

SRM Institute of Science and Technology

---

## License

This project is developed for educational and assignment purposes.