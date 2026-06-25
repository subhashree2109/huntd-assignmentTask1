import pandas as pd


class ReportGenerator:

    def generate(self, csv_file="../output/dataset.csv"):

        df = pd.read_csv(csv_file)

        report = []

        report.append("# Contributor Analysis Report\n")

        report.append(f"Total Contributors : {len(df)}\n")

        internal = len(df[df["classification"] == "Internal"])
        external = len(df[df["classification"] == "External"])

        report.append(f"Internal Contributors : {internal}\n")
        report.append(f"External Contributors : {external}\n")

        report.append("\n## Top Contributors\n")

        top = df.sort_values(
            by="contributions",
            ascending=False
        ).head(10)

        for _, row in top.iterrows():
            report.append(
                f"- {row['login']} ({row['contributions']} contributions)"
            )

        with open("../output/report.md", "w", encoding="utf-8") as f:
            f.write("\n".join(report))

        print("Report generated.")