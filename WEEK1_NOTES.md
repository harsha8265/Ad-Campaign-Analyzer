# Week 1 Deliverables and Work Log

## Deliverables

- `app.py`: Streamlit dashboard for uploaded or demo campaign data, with global filters, campaign comparisons, time-series views, and filtered CSV export.
- `sample_campaigns.csv`: synthetic sample data with date, platform, campaign, audience, goal, spend, clicks, conversions, and revenue.
- `requirements.txt`: Streamlit, pandas, and Plotly dependencies.
- `README.md`: setup instructions, CSV schema, and dashboard behavior.

## Prompt Log

Only prompts visible in the current conversation are recorded here. The original prompt used to create the dashboard is not present in the available chat history, so it is not reconstructed.

- Asked whether the project virtual environment had its packages installed.
- Asked whether the app could be started with `streamlit run app.py`.
- Asked why Streamlit requested an email during onboarding.
- Requested documentation of prompts, bugs, and iterations, and the Week 1 deliverables.

## Bugs and Findings

- No dashboard runtime failure was reported in this conversation.
- The email prompt is Streamlit's optional first-run onboarding, not an email request from this app; leaving it blank is sufficient.
- Code-review finding, now addressed: an unused CTR calculation was removed because the input schema does not include impressions. CTR remains unavailable until impressions are added and validated.
- Code-review findings, now addressed: summary CPC/CPA use `N/A` for zero denominators; negative spend/click/conversion rows and exact duplicate rows are removed with warnings; a currency selector supports display labels for USD, EUR, GBP, CAD, and AUD without doing currency conversion.
- Remaining data limitation: non-identical rows that may be business-level duplicates are retained because a campaign can legitimately have multiple audience or segment records on the same date. Negative revenue is retained for refunds or adjustments.

## Iterations

1. Confirmed the workspace uses `.venv` with Python 3.13.1 and that the listed Streamlit, pandas, and Plotly dependencies are installed.
2. Confirmed the documented launch command is `streamlit run app.py` from the project directory; the venv Python can also invoke Streamlit directly.
3. Identified the email prompt as optional Streamlit onboarding.
4. Added this prompt, issue, iteration, and deliverable record without changing dashboard behavior.
5. Removed the unused CTR calculation, changed zero-denominator summary ratios to `N/A`, added source-currency display selection, and added warnings for negative spend/click/conversion rows and exact duplicate rows.
6. Replaced deprecated Streamlit `use_container_width` arguments with `width="stretch"` and verified the app starts without those warnings.

## Submission Status

The Week 1 files are assembled in this project folder. No course portal or other external submission destination was provided, so this records local readiness and does not claim an external submission.