# Misleading vs. Honest Charts

A Python script that shows how the same crime data can be charted to support two opposite stories, and then redesigns it honestly.

## What it makes

1. `candidate_a_truncated_bar.png`: a bar chart with a truncated y-axis that exaggerates change
2. `candidate_b_oversized_line.png`: a line chart with an oversized y-axis that hides change
3. `honest_redesign.png`: a three-panel redesign showing totals, rate per 100,000 people and percent change

The data is synthetic. Edit the lists in the DATA section of the script to use real numbers.

`Salary_Analysis_by_Gender.xlsx` is a related Excel analysis comparing salary by gender.

## Run it

```
pip install matplotlib
python3 make_charts.py
```

**Skills:** Python, matplotlib, data visualization, data ethics, Excel
