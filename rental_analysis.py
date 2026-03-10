"""
Dubai Rental Transactions Analysis - Q3 2026
Analyzes rent data to identify:
1. Areas with highest transactions (New vs Renewal)
2. Breakdown by rental value bands
3. Most in-demand buildings/sub-communities
4. Focus on transactions above 90,000 AED
"""

import pandas as pd
import os

CSV_PATH = os.path.join(os.path.dirname(__file__), "rents-2026-03-10.csv")
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "rental_analysis_report.md")

def load_data():
    df = pd.read_csv(CSV_PATH, encoding="utf-8-sig")
    df["ANNUAL_AMOUNT"] = pd.to_numeric(df["ANNUAL_AMOUNT"], errors="coerce")
    df["CONTRACT_AMOUNT"] = pd.to_numeric(df["CONTRACT_AMOUNT"], errors="coerce")
    df["VERSION_EN"] = df["VERSION_EN"].str.strip()
    df["AREA_EN"] = df["AREA_EN"].str.strip()
    df["PROJECT_EN"] = df["PROJECT_EN"].str.strip()
    df["MASTER_PROJECT_EN"] = df["MASTER_PROJECT_EN"].str.strip()
    return df


def top_areas_by_transaction_type(df, n=30):
    """Top areas by total transactions, split into New vs Renewal."""
    pivot = (
        df.groupby(["AREA_EN", "VERSION_EN"])
        .size()
        .unstack(fill_value=0)
        .rename(columns=lambda c: c.strip())
    )
    for col in ["New", "Renewed"]:
        if col not in pivot.columns:
            pivot[col] = 0
    pivot["Total"] = pivot["New"] + pivot["Renewed"]
    pivot = pivot.sort_values("Total", ascending=False).head(n)
    pivot["New_Pct"] = (pivot["New"] / pivot["Total"] * 100).round(1)
    pivot["Renewed_Pct"] = (pivot["Renewed"] / pivot["Total"] * 100).round(1)
    return pivot[["New", "Renewed", "Total", "New_Pct", "Renewed_Pct"]]


def areas_by_rental_value_bands(df):
    """Break down transactions by rental value bands per area."""
    bins = [0, 30000, 50000, 70000, 90000, 120000, 150000, 200000, float("inf")]
    labels = [
        "0-30K", "30-50K", "50-70K", "70-90K",
        "90-120K", "120-150K", "150-200K", "200K+"
    ]
    df = df.copy()
    df["Rent_Band"] = pd.cut(df["ANNUAL_AMOUNT"], bins=bins, labels=labels, right=True)
    pivot = (
        df.groupby(["AREA_EN", "Rent_Band"])
        .size()
        .unstack(fill_value=0)
    )
    pivot["Total"] = pivot.sum(axis=1)
    pivot = pivot.sort_values("Total", ascending=False).head(25)
    return pivot


def above_90k_analysis(df):
    """Detailed analysis of transactions above 90,000 AED."""
    high = df[df["ANNUAL_AMOUNT"] > 90000].copy()

    # Top areas
    area_pivot = (
        high.groupby(["AREA_EN", "VERSION_EN"])
        .size()
        .unstack(fill_value=0)
    )
    for col in ["New", "Renewed"]:
        if col not in area_pivot.columns:
            area_pivot[col] = 0
    area_pivot["Total"] = area_pivot["New"] + area_pivot["Renewed"]
    area_pivot = area_pivot.sort_values("Total", ascending=False)

    # Average rent per area (above 90K)
    area_avg = (
        high.groupby("AREA_EN")["ANNUAL_AMOUNT"]
        .agg(["mean", "median", "count"])
        .rename(columns={"mean": "Avg_Rent", "median": "Median_Rent", "count": "Transactions"})
        .sort_values("Transactions", ascending=False)
    )
    area_avg["Avg_Rent"] = area_avg["Avg_Rent"].round(0).astype(int)
    area_avg["Median_Rent"] = area_avg["Median_Rent"].round(0).astype(int)

    # Top buildings/projects above 90K
    proj = high[high["PROJECT_EN"].notna() & (high["PROJECT_EN"] != "")]
    proj_stats = (
        proj.groupby(["AREA_EN", "PROJECT_EN"])
        .agg(
            Transactions=("ANNUAL_AMOUNT", "count"),
            Avg_Rent=("ANNUAL_AMOUNT", "mean"),
            Median_Rent=("ANNUAL_AMOUNT", "median"),
            New=("VERSION_EN", lambda x: (x == "New").sum()),
            Renewed=("VERSION_EN", lambda x: (x == "Renewed").sum()),
        )
        .sort_values("Transactions", ascending=False)
    )
    proj_stats["Avg_Rent"] = proj_stats["Avg_Rent"].round(0).astype(int)
    proj_stats["Median_Rent"] = proj_stats["Median_Rent"].round(0).astype(int)

    return area_pivot, area_avg, proj_stats, high


def top_buildings_overall(df, n=30):
    """Top buildings/projects by transaction count overall."""
    proj = df[df["PROJECT_EN"].notna() & (df["PROJECT_EN"] != "")]
    pivot = (
        proj.groupby(["AREA_EN", "PROJECT_EN", "VERSION_EN"])
        .size()
        .unstack(fill_value=0)
    )
    for col in ["New", "Renewed"]:
        if col not in pivot.columns:
            pivot[col] = 0
    pivot["Total"] = pivot["New"] + pivot["Renewed"]
    pivot = pivot.sort_values("Total", ascending=False).head(n)
    return pivot[["New", "Renewed", "Total"]]


def fmt_table(df, title=""):
    """Format a DataFrame as a markdown table."""
    lines = []
    if title:
        lines.append(f"### {title}\n")
    lines.append(df.to_markdown())
    lines.append("")
    return "\n".join(lines)


def generate_report(df):
    sections = []
    sections.append("# Dubai Rental Transactions Analysis\n")
    sections.append(f"**Data file:** rents-2026-03-10.csv  ")
    sections.append(f"**Total transactions:** {len(df):,}  ")

    new_count = (df["VERSION_EN"] == "New").sum()
    renewal_count = (df["VERSION_EN"] == "Renewed").sum()
    sections.append(f"**New contracts:** {new_count:,} ({new_count/len(df)*100:.1f}%)  ")
    sections.append(f"**Renewals:** {renewal_count:,} ({renewal_count/len(df)*100:.1f}%)  ")
    sections.append(f"**Average annual rent:** {df['ANNUAL_AMOUNT'].mean():,.0f} AED  ")
    sections.append(f"**Median annual rent:** {df['ANNUAL_AMOUNT'].median():,.0f} AED\n")

    # Section 1: Top areas by transaction volume
    top_areas = top_areas_by_transaction_type(df, n=30)
    sections.append("---\n")
    sections.append("## 1. Top Areas by Transaction Volume (New vs Renewal)\n")
    sections.append(top_areas.to_markdown())
    sections.append("")

    # Section 2: Areas by rental value bands
    band_table = areas_by_rental_value_bands(df)
    sections.append("---\n")
    sections.append("## 2. Top Areas by Rental Value Bands (AED)\n")
    sections.append(band_table.to_markdown())
    sections.append("")

    # Section 3: Top buildings/projects overall
    buildings = top_buildings_overall(df, n=30)
    sections.append("---\n")
    sections.append("## 3. Most In-Demand Buildings / Projects (Overall)\n")
    sections.append(buildings.to_markdown())
    sections.append("")

    # Section 4: Above 90K AED deep-dive
    area_pivot_90k, area_avg_90k, proj_stats_90k, high_df = above_90k_analysis(df)
    above_pct = len(high_df) / len(df) * 100

    sections.append("---\n")
    sections.append("## 4. Transactions Above 90,000 AED — Deep Dive\n")
    sections.append(f"**Transactions above 90K AED:** {len(high_df):,} ({above_pct:.1f}% of total)  ")
    sections.append(f"**Average rent (>90K):** {high_df['ANNUAL_AMOUNT'].mean():,.0f} AED  ")
    sections.append(f"**Median rent (>90K):** {high_df['ANNUAL_AMOUNT'].median():,.0f} AED\n")

    sections.append("### 4a. Top Areas Above 90K (New vs Renewal)\n")
    sections.append(area_pivot_90k.head(30).to_markdown())
    sections.append("")

    sections.append("### 4b. Top Areas Above 90K — Avg & Median Rent\n")
    sections.append(area_avg_90k.head(30).to_markdown())
    sections.append("")

    sections.append("### 4c. Most In-Demand Buildings / Projects Above 90K AED\n")
    sections.append(proj_stats_90k.head(40).to_markdown())
    sections.append("")

    # Section 5: High-attention areas summary
    sections.append("---\n")
    sections.append("## 5. Highest-Attention Areas (Above 90K AED) — Summary\n")
    sections.append("Areas receiving the most market attention in the premium segment (>90K AED),")
    sections.append("ranked by total transaction count with key demand indicators:\n")

    summary = (
        high_df.groupby("AREA_EN")
        .agg(
            Total_Txns=("ANNUAL_AMOUNT", "count"),
            Avg_Rent=("ANNUAL_AMOUNT", "mean"),
            Median_Rent=("ANNUAL_AMOUNT", "median"),
            Max_Rent=("ANNUAL_AMOUNT", "max"),
            New=("VERSION_EN", lambda x: (x == "New").sum()),
            Renewed=("VERSION_EN", lambda x: (x == "Renewed").sum()),
            Top_Project=("PROJECT_EN", lambda x: x.value_counts().index[0] if len(x.value_counts()) > 0 and x.value_counts().index[0] != "" else "N/A"),
        )
        .sort_values("Total_Txns", ascending=False)
        .head(25)
    )
    summary["Avg_Rent"] = summary["Avg_Rent"].round(0).astype(int)
    summary["Median_Rent"] = summary["Median_Rent"].round(0).astype(int)
    summary["Max_Rent"] = summary["Max_Rent"].round(0).astype(int)
    summary["New_Pct"] = (summary["New"] / summary["Total_Txns"] * 100).round(1)

    sections.append(summary.to_markdown())
    sections.append("")

    return "\n".join(sections)


def main():
    print("Loading data...")
    df = load_data()
    print(f"Loaded {len(df):,} transactions.")

    print("Generating report...")
    report = generate_report(df)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"Report written to {OUTPUT_PATH}")
    print("\n" + report)


if __name__ == "__main__":
    main()
