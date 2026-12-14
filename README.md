# Ad Campaign Performance Analyzer

A Streamlit dashboard for campaign CSV analysis across Facebook, Instagram, Pinterest, Twitter, and other channels.

## Run locally
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## CSV schema
Required: `date`, `platform` (or `channel`), `campaign`, `spend` (or `cost`), `clicks`, `conversions`.
Optional: `audience`, `campaign_goal` (or `goal`), `revenue` (or `conversion_value`).

The app recognizes several common alternative column names. ROI is calculated as
`(revenue - spend) / spend * 100`. Without revenue/conversion value, ROI is marked
unavailable rather than guessed.

Use the sidebar currency selector to label amounts as USD, EUR, GBP, CAD, or AUD.
This changes formatting only and does not convert values; use one currency throughout
the uploaded file. Numeric values should use a period as the decimal separator and
commas only as thousands separators. Rows with invalid dates or required numeric
values, or with negative spend/clicks/conversions, are removed with a warning. Exact
duplicate rows are also removed with a warning; rows that differ are retained. Negative
revenue is allowed to represent refunds or adjustments. CPC and CPA display `N/A` when
clicks or conversions are zero.

## Views and behavior
- Overview: spend, clicks, conversions, cost per click, cost per conversion, ROI (when possible), and spend-versus-conversions trend.
- Platform Comparison: channel-level spend, clicks, conversions, efficiency, and ROI when revenue is present.
- Campaign Details: searchable table and filtered CSV download.
- Time Series: daily, weekly, or monthly trends.
- Global date, channel, audience, and goal filters apply to every view.
- Empty global filters and empty campaign searches display clear messages.

The included `sample_campaigns.csv` is synthetic demo data only.

## Week 1 submission notes
See [WEEK1_NOTES.md](WEEK1_NOTES.md) for the available prompt log, iteration notes, known issues, and deliverable checklist.
