import os
import pandas as pd


class DatasetExporter:

    def export(self, contributors):

        os.makedirs("../output", exist_ok=True)

        df = pd.DataFrame(contributors)

        columns = [
            "repository",
            "login",
            "name",
            "classification",
            "contributions",
            "share",
            "company",
            "linkedin_url",
            "job_title",
            "company_name",
            "location",
            "profile"
        ]

        # Add missing columns if they don't exist
        for col in columns:
            if col not in df.columns:
                df[col] = ""

        df = df[columns]

        output_file = "../output/dataset.csv"

        df.to_csv(output_file, index=False)

        print(f"\nDataset exported to {output_file}")