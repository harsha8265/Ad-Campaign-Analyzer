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
unavailable rather than guessed. Currency is displayed in USD; change formatting if
your source data uses another currency.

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
