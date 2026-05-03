import pandas as pd
import numpy as np

def generate_ai_insights(df, cat_col, val_col):
    df = df.dropna(subset=[cat_col, val_col])

    grouped = df.groupby(cat_col)[val_col].mean().sort_values(ascending=False)

    overall_mean = df[val_col].mean()
    highest = grouped.iloc[0]
    lowest = grouped.iloc[-1]

    highest_cat = grouped.index[0]
    lowest_cat = grouped.index[-1]

    gap = highest - lowest
    gap_pct = (gap / overall_mean) * 100 if overall_mean else 0

    std_dev = df[val_col].std()

    # OUTLIERS
    q1 = df[val_col].quantile(0.25)
    q3 = df[val_col].quantile(0.75)
    iqr = q3 - q1

    outliers = df[
        (df[val_col] < q1 - 1.5 * iqr) |
        (df[val_col] > q3 + 1.5 * iqr)
    ]

    # TREND
    trend = "stable"
    if grouped.is_monotonic_increasing:
        trend = "increasing"
    elif grouped.is_monotonic_decreasing:
        trend = "decreasing"

    # EXECUTIVE SUMMARY
    summary = f"""
### 🧾 Executive Summary

The dataset shows a **{'high imbalance' if gap_pct > 30 else 'moderate balance'}** in {val_col} across {cat_col}.

Top performer: **{highest_cat} ({highest:.2f})**  
Lowest performer: **{lowest_cat} ({lowest:.2f})**

Gap: **{gap_pct:.1f}%** → {'Significant inequality' if gap_pct > 30 else 'Acceptable variation'}

Trend: **{trend}**

{'Outliers detected which may impact analysis.' if len(outliers) > 0 else 'No major anomalies detected.'}
"""

    # INSIGHTS
    insights = [
        f"Average {val_col}: {overall_mean:.2f}",
        f"Highest: {highest_cat}",
        f"Lowest: {lowest_cat}",
        f"Gap: {gap_pct:.1f}%"
    ]

    # RISKS
    risks = []
    if gap_pct > 25:
        risks.append("High imbalance across categories")
    if std_dev > overall_mean * 0.3:
        risks.append("High variability")
    if len(outliers) > 0:
        risks.append("Presence of outliers")
    if not risks:
        risks.append("System stable")

    # ACTIONS
    actions = []
    if gap_pct > 25:
        actions.append("Balance category performance")
    if std_dev > overall_mean * 0.3:
        actions.append("Standardize operations")
    if len(outliers) > 0:
        actions.append("Investigate anomalies")
    if not actions:
        actions.append("Maintain current strategy")

    # OUTPUT
    text = summary + "\n\n### Key Insights\n"
    for i in insights:
        text += f"- {i}\n"

    text += "\n### Problems / Risks\n"
    for r in risks:
        text += f"- {r}\n"

    text += "\n### Action Suggestions\n"
    for a in actions:
        text += f"- {a}\n"

    text += "\n### Explainability\n"
    text += f"- Std Dev: {std_dev:.2f}\n"
    text += f"- Outliers: {len(outliers)}\n"

    return text