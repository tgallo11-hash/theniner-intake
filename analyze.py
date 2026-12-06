"""Rebuild UNC Charlotte first-year admissions results and a one-year backtest."""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ("applied", "admitted", "enrolled")
GROUPS = {"In-state", "Out-of-state", "International"}


def load_cohorts():
    years = defaultdict(dict)
    with (ROOT / "admissions.csv").open(newline="") as source:
        for row in csv.DictReader(source):
            year, group = int(row["fall"]), row["address_group"]
            counts = tuple(int(row[key]) for key in FIELDS)
            if group in years[year] or not 0 <= counts[2] <= counts[1] <= counts[0] or counts[1] == 0:
                raise ValueError(f"Invalid row for {year} {group}")
            years[year][group] = counts
    if set(years) != {2023, 2024, 2025} or any(set(rows) != GROUPS for rows in years.values()):
        raise ValueError("Expected all three address groups for fall 2023–2025")
    return years


def totals(groups):
    return tuple(sum(segment[i] for segment in groups.values()) for i in range(len(FIELDS)))


def forecast(years):
    prior, current = years[2024], years[2025]
    _, prior_admits, prior_enrolled = totals(prior)
    _, current_admits, actual = totals(current)
    pooled = current_admits * prior_enrolled / prior_admits
    segmented = sum(current[group][1] * enrolled / admitted
                    for group, (_, admitted, enrolled) in prior.items())
    return pooled, segmented, actual


def chart(years):
    import matplotlib.pyplot as plt

    years_ordered = sorted(years)
    counts = [totals(years[year]) for year in years_ordered]
    enrolled = [row[2] for row in counts]
    yields = [100 * row[2] / row[1] for row in counts]
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4))
    specs = (
        (enrolled, "First-year students enrolled", "#00634b", 5800, lambda x: f"{x:,}"),
        (yields, "Share of admitted students who enrolled", "#3f628c", 31, lambda x: f"{x:.1f}%"),
    )
    for ax, (values, title, color, top, label) in zip(axes, specs):
        bars = ax.bar(list(map(str, years_ordered)), values, color=color, width=0.55)
        ax.bar_label(bars, labels=list(map(label, values)), padding=5, fontsize=11)
        ax.set_ylim(0, top)
        ax.set_title(title, loc="left", fontsize=11.5, fontweight="bold")
        ax.spines[["top", "left", "right"]].set_visible(False)
        ax.set_yticks([])
        ax.tick_params(length=0)
    fig.suptitle("UNC Charlotte enrolled more first-years as yield fell", x=0.05, ha="left",
                 fontsize=18, fontweight="bold")
    fig.text(0.05, 0.035, "Source: UNC Charlotte Common Data Set, Section C1 · Fall 2023–2025",
             fontsize=9, color="#44536a")
    fig.tight_layout(rect=(0.035, 0.11, 0.99, 0.85))
    fig.savefig(ROOT / "enrollment_and_yield.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chart", action="store_true", help="Rebuild the chart using matplotlib")
    args = parser.parse_args()
    years = load_cohorts()
    for year in sorted(years):
        applied, admitted, enrolled = totals(years[year])
        print(f"Fall {year}: {applied:,} applied, {admitted:,} admitted, {enrolled:,} enrolled; "
              f"{enrolled / admitted:.2%} yield")
    pooled, segmented, actual = forecast(years)
    for model, estimate in [("Pooled yield", pooled), ("Address-group yields", segmented)]:
        print(f"{model}: {estimate:,.0f} estimated vs {actual:,} actual; "
              f"{abs(estimate - actual):,.0f} absolute error")
    if args.chart:
        chart(years)


if __name__ == "__main__":
    main()
