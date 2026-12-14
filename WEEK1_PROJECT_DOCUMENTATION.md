# Week 1 Project Documentation: Ad Campaign Performance Analyzer

## Project Overview

I built the Ad Campaign Performance Analyzer to make campaign results easier to explore than they are in a raw spreadsheet. It is a Streamlit app that reads campaign data from a CSV and lets me compare advertising channels, look up individual campaigns, and see how results change over time. I used pandas to clean and aggregate the data, Plotly to create interactive charts, and Streamlit to build the interface.

I organized the dashboard into four tabs: Overview, Platform Comparison, Campaign Details, and Time Series. I also added a sidebar for uploading a CSV, turning demo data on or off, and filtering by date, channel, audience, and campaign goal. Those filters affect every tab. I included synthetic demo data so I can explore the app before I have a real campaign export.

## Project Files and Scope

- `app.py` contains the Streamlit interface, CSV normalization and validation, metric calculations, filters, charts, and download behavior.
- `sample_campaigns.csv` is the synthetic dataset used for the demo.
- `requirements.txt` lists Streamlit, pandas, and Plotly, which the app uses for the interface, data handling, and charts.
- `README.md` explains setup, the CSV schema, and the dashboard views.
- `screenshots/` contains the four dashboard screenshots used in this write-up.
- `WEEK1_PROJECT_DOCUMENTATION.md`, `WEEK1_PROJECT_DOCUMENTATION.docx`, and `WEEK1_VIDEO_SCRIPT.md` contain my project write-up and demo materials.

The app is a small CSV-based analysis tool. It does not connect to advertising platform APIs, use a database, or make automated budget recommendations. It displays descriptive summaries of the data I provide.

## How the App Works

The app processes an uploaded CSV in a few steps:

1. It reads the CSV and normalizes column names by trimming spaces, converting them to lowercase, and replacing spaces with underscores.
2. It maps common alternate names to the app's standard names. For example, `channel` becomes `platform`, `cost` becomes `spend`, and `conversion_value` becomes `revenue`.
3. It checks for the required columns: date, platform, campaign, spend, clicks, and conversions. If any are missing, it shows which columns are needed.
4. It parses dates and numeric values. Dollar signs and commas are removed from spend, clicks, conversions, and revenue before numeric conversion.
5. It fills missing audience and campaign-goal columns with `Unspecified`, then removes rows with invalid dates or required numeric values and reports how many were removed.
6. It removes rows with negative spend, clicks, or conversions and reports the count. Negative revenue is retained because it can represent refunds or adjustments.
7. It removes exact duplicate rows and reports the count. Rows with different values are retained, even if they refer to the same campaign and date.
8. It applies the global filters and uses the resulting rows to calculate metrics, draw charts, populate the campaign table, and prepare the CSV download.

If the CSV cannot be read, the app displays an error. If it has no required columns or no valid rows, the app explains the problem and stops before rendering the dashboard. If filters return no rows, it displays a warning instead of empty charts. Searching for a campaign with no matches displays a separate message.

## Dashboard Tabs

- **Overview:** Shows total spend, clicks, conversions, cost per click, and cost per conversion. When revenue is present, it also shows revenue, ROI, and ROAS. The main chart combines daily spend bars with a conversions line on a second axis. A second chart compares ROI by channel when revenue is available.
- **Platform Comparison:** Groups the filtered data by platform. It displays spend and conversions charts plus a table with spend, clicks, conversions, cost per click, and cost per conversion. Revenue and ROI columns are added when revenue is available.
- **Campaign Details:** Shows the filtered campaign rows, newest date first. The search matches part of a campaign name without regard to capitalization. The download button exports the currently filtered and searched rows as `filtered_campaigns.csv`.
- **Time Series:** The controls and chart are explained in the dedicated Time Series View section below.

## Time Series View

This tab has two controls. **Metric** lets me choose spend, clicks, or conversions; revenue appears as an option when the filtered data includes revenue. **Time grouping** changes the aggregation to daily, weekly, or monthly.

The first chart draws a separate line for each platform. The second chart is an area chart of the total for all selected platforms. Both charts use the global filters. Figure 4 in the screenshot gallery shows daily spend from October 1–6, 2026. A platform can drop to zero on a date with no row for that platform because the app resamples daily sums; it means no amount was recorded for that platform on that date in this dataset.

## Metric Definitions

- **Cost per click (CPC):** total spend divided by total clicks. The summary shows `N/A` when there are no clicks.
- **Cost per conversion (CPA):** total spend divided by total conversions. The summary shows `N/A` when there are no conversions.
- **Return on ad spend (ROAS):** total revenue divided by total spend, shown as a multiplier such as `4.34x`.
- **Return on investment (ROI):** `(total revenue - total spend) / total spend * 100`, shown as a percentage.

ROI and ROAS are only meaningful when revenue is provided. If revenue is missing, the app marks ROI and ROAS unavailable rather than estimating them. If total spend is zero, it displays `N/A` for ROI and ROAS instead of dividing by zero. The platform table leaves CPC and CPA blank for a platform with a zero denominator, while the top-level summary explicitly shows `N/A`.

The sidebar currency selector supports USD, EUR, GBP, CAD, and AUD display labels. It does not perform exchange-rate conversion. The CSV should use a single currency and dot-decimal numeric formatting, with commas reserved for thousands separators. Negative revenue is allowed for refunds or adjustments; negative spend, clicks, and conversions are removed with a warning.

## Application Screenshots

These screenshots were captured from the running app with the built-in demo data and the default global filters. I describe what each view is showing below it. The metric values in the first screenshot are also written out here because the compact metric tiles can shorten long dollar amounts on screen.

![Overview tab showing demo KPIs and the spend-versus-conversions chart](screenshots/01-overview-cropped.png)

**Figure 1. Overview.** The app shows 12 of 12 demo records. Across those rows, total spend is **$10,150.00**, clicks are **9,750**, conversions are **441**, and revenue is **$44,050.00**. The resulting ROI is **334.0%** and ROAS is **4.34x**. This screenshot focuses on the KPI tiles; below them, the app plots daily spend and conversions together. The long dollar values are shortened in the screenshot because of the tile width. These are synthetic demo results, not actual advertising performance.

![Platform Comparison tab showing spend and conversions by platform](screenshots/02-platform-comparison-cropped.png)

**Figure 2. Platform Comparison.** The two bar charts compare total spend and total conversions for Facebook, Instagram, Pinterest, and Twitter. The table below the charts adds efficiency measures such as CPC and cost per conversion. The values come from the same filtered records as the Overview.

![Campaign Details tab showing search and filtered campaign rows](screenshots/03-campaign-details-cropped.png)

**Figure 3. Campaign Details.** This view lists campaign rows with the most recent dates first. I can search campaign names and download the remaining rows as a CSV. Some columns extend past the visible width of the screenshot, but they are available in the interactive table.

![Time Series chart showing daily spend by platform](screenshots/04-time-series-chart.png)

**Figure 4. Time Series.** The line chart shows daily spend for each platform over the sample date range. The controls above the chart in the app let me switch the metric and choose daily, weekly, or monthly grouping. The chart is cropped here to make the lines, dates, and legend easier to see.

## Data Used

I used the included `sample_campaigns.csv` for the demo. It has 12 synthetic records from October 1–6, 2026, covering Facebook, Instagram, Pinterest, and Twitter. Each row includes a campaign, audience, goal, spend, clicks, conversions, and revenue. The numbers are made up for demonstration and are not real advertising results or customer data.

When I upload my own CSV, the app needs date, platform (or channel), campaign, spend (or cost), clicks, and conversions. Audience, campaign goal, and revenue are optional. Revenue is needed to calculate ROI and ROAS. I added common alternate column names so the app can accept differently labeled exports. Rows with invalid dates or required numeric values are removed. The dashboard currently formats currency as USD.

## Prompts I Used

I used AI assistance during setup and while documenting the project. The original prompt used to create the first version of the dashboard is not in the chat history I have, so I have not tried to recreate it. These are the prompts I can confirm from my project workflow:

- “Is the nenv all ready with the packages installed” — I checked the `.venv` and compared the installed packages with `requirements.txt`.
- “can I run using `streamlit run app.py`” — I confirmed how to start the app.
- “why its asking for streamlit onboarding emails and my email” — I learned that the email prompt was optional Streamlit onboarding, not part of my app.
- “Document your prompts, bugs, and iterations, then submit the same Week 1 deliverables.” — I used this to organize the work log and Week 1 materials.
- “what should be the githubdescription for this Ad Campaign Analyzer” — I got help writing a short description for the repository.

I also used AI help to check the GitHub destination and work through the push and authentication questions.

## What I Tried

1. I checked the project files and sample CSV to understand the dashboard's inputs and features.
2. I checked the `.venv` environment and confirmed that Streamlit, pandas, and Plotly were installed.
3. I ran the app with `streamlit run app.py` and explored it using the built-in demo records.
4. When Streamlit asked for an email on first launch, I checked whether it came from my app and learned that I could skip the optional onboarding prompt.
5. I reviewed the metrics and filters, documented a CTR limitation, and recorded the workflow and prompts I could verify.
6. I uploaded the code to my personal GitHub repository and checked that the files appeared on the `main` branch.

## Bugs, Limitations, and Fixes

I did not run into a dashboard crash while checking the demo data. During review, I found and fixed several issues:

- **Unused CTR calculation:** I removed the calculation because the input schema does not include impressions and the value was never displayed. I would add CTR only after adding and validating an impressions column.
- **Zero-denominator costs:** CPC and CPA now show `N/A` in the summary when there are no clicks or conversions. The platform comparison table leaves those ratios blank for the affected platform.
- **Currency display:** I added a selector for USD, EUR, GBP, CAD, and AUD. It changes labels and symbols only; the app does not convert currencies. The file must contain one currency using dot-decimal numbers.
- **Negative and duplicate records:** Rows with negative spend, clicks, or conversions are removed with a warning. Exact duplicate rows are removed with a warning, while non-identical rows are preserved. Negative revenue is retained for refunds or accounting adjustments.

The app still does not determine whether non-identical rows are business-level duplicates, since the same campaign can legitimately have multiple audience or segment records on one date. The sample dataset is synthetic, so I would replace it and check the source data before using the dashboard for real decisions.

## What I Learned

- I learned that agreeing on the required CSV columns early makes the rest of the dashboard easier to build and test.
- Supporting common column-name variations makes the app more practical for real exports.
- I should show a metric as unavailable when its required data is missing instead of guessing a value.
- I added checks for negative spend/click/conversion values and exact duplicate rows, while keeping negative revenue available for refunds or adjustments.
- Demo data makes it easier to try the dashboard, but it needs to be clearly labeled as synthetic.
- I learned to distinguish Streamlit's setup messages from behavior that comes from my own app.
- I kept the prompt log limited to prompts I could verify instead of filling in the missing original build prompt from memory.

## Repository and Running the App

I uploaded the code to my personal repository: https://github.com/harsha8265/Ad-Campaign-Analyzer

To run it locally, I install the packages from `requirements.txt` and run this command from the project folder:

```powershell
streamlit run app.py
```

The demo data is on by default. To explore real results, I can upload a CSV that follows the schema in `README.md`.

## Week 1 Deliverables

- Project documentation: I created `WEEK1_PROJECT_DOCUMENTATION.docx` with four screenshots of the app. The PNG files are also in `screenshots/`. If the course requires a Google Doc, I can upload or import the Word file into Google Drive and share it.
- Video demo: I prepared `WEEK1_VIDEO_SCRIPT.md` as a guide for recording a walkthrough under five minutes.
- Code: my app and supporting files are in the personal GitHub repository linked above.