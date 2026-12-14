import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Ad Campaign Performance Analyzer", page_icon="📊", layout="wide")

st.title("📊 Ad Campaign Performance Analyzer")
st.caption("Compare campaign spend, clicks, conversions, and return across advertising channels.")

ALIASES = {
    "date": ["date", "day", "report_date", "campaign_date"],
    "platform": ["platform", "channel", "ad_platform", "network"],
    "audience": ["audience", "audience_segment", "segment", "target_audience"],
    "campaign_goal": ["campaign_goal", "goal", "objective", "campaign_objective"],
    "campaign": ["campaign", "campaign_name", "name", "ad_campaign"],
    "spend": ["spend", "cost", "amount_spent", "ad_spend", "total_spend"],
    "clicks": ["clicks", "link_clicks", "total_clicks"],
    "conversions": ["conversions", "purchases", "leads", "results"],
    "revenue": ["revenue", "conversion_value", "sales", "attributed_revenue", "value"],
}

CURRENCY_SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£", "CAD": "CA$", "AUD": "A$"}

def format_currency(value, currency):
    return f"{CURRENCY_SYMBOLS[currency]}{value:,.2f}"

def normalize_columns(frame):
    frame = frame.copy()
    normalized = {str(c).strip().lower().replace(" ", "_"): c for c in frame.columns}
    rename = {}
    for target, aliases in ALIASES.items():
        for alias in aliases:
            if alias in normalized:
                rename[normalized[alias]] = target
                break
    return frame.rename(columns=rename)

def prepare_data(frame):
    df = normalize_columns(frame)
    warnings = []
    required = ["date", "platform", "campaign", "spend", "clicks", "conversions"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        return None, missing, warnings
    if "audience" not in df: df["audience"] = "Unspecified"
    if "campaign_goal" not in df: df["campaign_goal"] = "Unspecified"
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for c in ["spend", "clicks", "conversions"]:
        cleaned = df[c].astype(str).str.replace(r"[^0-9,.\-]", "", regex=True).str.replace(",", "", regex=False)
        df[c] = pd.to_numeric(cleaned, errors="coerce")
    if "revenue" in df:
        cleaned = df["revenue"].astype(str).str.replace(r"[^0-9,.\-]", "", regex=True).str.replace(",", "", regex=False)
        df["revenue"] = pd.to_numeric(cleaned, errors="coerce")
    df["platform"] = df["platform"].astype(str).str.strip()
    invalid_mask = df[["date", "spend", "clicks", "conversions"]].isna().any(axis=1)
    invalid_count = int(invalid_mask.sum())
    if invalid_count:
        warnings.append(f"Removed {invalid_count} row(s) with invalid dates or required numeric values.")
    df = df.loc[~invalid_mask].copy()

    negative_mask = df[["spend", "clicks", "conversions"]].lt(0).any(axis=1)
    negative_count = int(negative_mask.sum())
    if negative_count:
        warnings.append(f"Removed {negative_count} row(s) with negative spend, clicks, or conversions.")
    df = df.loc[~negative_mask].copy()

    duplicate_count = int(df.duplicated().sum())
    if duplicate_count:
        warnings.append(f"Removed {duplicate_count} exact duplicate row(s); rows with different values are kept.")
        df = df.drop_duplicates(keep="first")
    return df.reset_index(drop=True), [], warnings

def metrics(df, currency):
    spend = df["spend"].sum()
    clicks = df["clicks"].sum()
    conv = df["conversions"].sum()
    cpc = format_currency(spend / clicks, currency) if clicks else "N/A"
    cpa = format_currency(spend / conv, currency) if conv else "N/A"
    out = {"Spend": format_currency(spend, currency), "Clicks": f"{clicks:,.0f}", "Conversions": f"{conv:,.0f}", "Cost / conversion": cpa, "Cost / click": cpc}
    if "revenue" in df.columns and df["revenue"].notna().any():
        revenue = df["revenue"].sum()
        out["Revenue"] = format_currency(revenue, currency)
        out["ROI"] = f"{((revenue-spend)/spend*100):,.1f}%" if spend else "N/A"
        out["ROAS"] = f"{(revenue/spend):,.2f}x" if spend else "N/A"
    else:
        out["ROI"] = "N/A"
    return out

with st.sidebar:
    st.header("Data")
    uploaded = st.file_uploader("Upload campaign CSV", type=["csv"])
    st.caption("Expected fields: date, platform, campaign, spend, clicks, conversions. Audience and campaign_goal are optional. Add revenue to calculate ROI.")
    currency = st.selectbox("Currency used in the CSV", list(CURRENCY_SYMBOLS), help="Changes display formatting only; it does not convert values. Use one currency throughout the file.")
    demo = st.toggle("Use built-in demo data", value=uploaded is None)

if uploaded is not None:
    try:
        raw = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read the CSV: {exc}")
        st.stop()
elif demo:
    raw = pd.DataFrame([
        ["2026-10-01","Facebook","Prospecting - Fall","Broad","Awareness",1200,840,36,3600],
        ["2026-10-01","Instagram","Creator Launch","Lifestyle","Conversions",950,1100,52,5200],
        ["2026-10-02","Pinterest","Holiday Boards","Home Decor","Traffic",500,620,18,1500],
        ["2026-10-02","Twitter","Product Updates","Tech","Leads",700,530,21,2100],
        ["2026-10-03","Facebook","Retargeting - Fall","Warm","Conversions",850,610,49,4900],
        ["2026-10-03","Instagram","Creator Launch","Lifestyle","Conversions",1020,1260,61,6100],
        ["2026-10-04","Pinterest","Holiday Boards","Home Decor","Traffic",560,690,23,1900],
        ["2026-10-04","Twitter","Product Updates","Tech","Leads",640,490,19,1900],
        ["2026-10-05","Facebook","Prospecting - Fall","Broad","Awareness",1300,910,40,4000],
        ["2026-10-05","Instagram","Story Sale","Value Shoppers","Conversions",1100,1390,70,7700],
        ["2026-10-06","Pinterest","Holiday Boards","Home Decor","Traffic",610,740,27,2400],
        ["2026-10-06","Twitter","Product Updates","Tech","Leads",720,570,25,2750],
    ], columns=["date","platform","campaign","audience","campaign_goal","spend","clicks","conversions","revenue"])
else:
    st.info("Upload a campaign CSV or switch on the built-in demo data to explore the dashboard.")
    st.stop()

df, missing, data_warnings = prepare_data(raw)
if missing:
    st.error("Missing required columns: " + ", ".join(missing))
    st.markdown("Please include date, platform/channel, campaign, spend, clicks, and conversions. Column names such as `cost` or `ad_platform` are also recognized.")
    st.stop()
for message in data_warnings:
    st.warning(message)
if df.empty:
    st.warning("The file loaded, but no rows had valid dates and numeric spend/clicks/conversions.")
    st.stop()

with st.sidebar:
    st.divider()
    st.header("Global filters")
    min_date, max_date = df["date"].min().date(), df["date"].max().date()
    date_range = st.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    platforms = sorted(df["platform"].dropna().unique().tolist())
    chosen_platforms = st.multiselect("Channel", platforms, default=platforms)
    audiences = sorted(df["audience"].dropna().astype(str).unique().tolist())
    chosen_audiences = st.multiselect("Audience", audiences, default=audiences)
    goals = sorted(df["campaign_goal"].dropna().astype(str).unique().tolist())
    chosen_goals = st.multiselect("Campaign goal", goals, default=goals)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
else:
    start = end = pd.Timestamp(date_range)
filtered = df[
    df["date"].between(start, end)
    & df["platform"].isin(chosen_platforms)
    & df["audience"].astype(str).isin(chosen_audiences)
    & df["campaign_goal"].astype(str).isin(chosen_goals)
].copy()

st.caption(f"Showing {len(filtered):,} of {len(df):,} records")
if filtered.empty:
    st.warning("No campaigns match these filters. Adjust the date range, channel, audience, or campaign goal.")
    st.stop()

tab_overview, tab_platform, tab_campaign, tab_time = st.tabs(["Overview", "Platform Comparison", "Campaign Details", "Time Series"])

with tab_overview:
    st.subheader("Performance overview")
    vals = metrics(filtered, currency)
    preferred = ["Spend", "Clicks", "Conversions", "ROI", "Revenue", "Cost / conversion", "Cost / click", "ROAS"]
    items = [(k, vals[k]) for k in preferred if k in vals]
    cols = st.columns(min(4, len(items)))
    for i, (label, value) in enumerate(items):
        cols[i % len(cols)].metric(label, value)
    st.caption("ROI = (attributed revenue − ad spend) ÷ ad spend. ROI is shown only when the CSV includes revenue or conversion value. Negative revenue is allowed for refunds or adjustments.")
    daily = filtered.groupby("date", as_index=False).agg(spend=("spend","sum"), conversions=("conversions","sum"))
    fig = go.Figure()
    fig.add_trace(go.Bar(x=daily["date"], y=daily["spend"], name=f"Spend ({currency})", yaxis="y"))
    fig.add_trace(go.Scatter(x=daily["date"], y=daily["conversions"], name="Conversions", mode="lines+markers", yaxis="y2"))
    fig.update_layout(title="Spend vs. conversions over time", xaxis_title="Date", yaxis=dict(title=f"Spend ({currency})"), yaxis2=dict(title="Conversions", overlaying="y", side="right"), legend_title="Metric")
    st.plotly_chart(fig, width="stretch")
    if "revenue" in filtered and filtered["revenue"].notna().any():
        st.subheader("Return by channel")
        by_channel = filtered.groupby("platform", as_index=False).agg(spend=("spend","sum"), revenue=("revenue","sum"))
        by_channel["ROI (%)"] = ((by_channel["revenue"]-by_channel["spend"])/by_channel["spend"]*100).where(by_channel["spend"] != 0)
        st.plotly_chart(px.bar(by_channel, x="platform", y="ROI (%)", title="ROI by channel (%)"), width="stretch")

with tab_platform:
    st.subheader("Platform comparison")
    by_platform = filtered.groupby("platform", as_index=False).agg(spend=("spend","sum"), clicks=("clicks","sum"), conversions=("conversions","sum"))
    by_platform[f"Cost per click ({currency})"] = by_platform["spend"] / by_platform["clicks"].replace(0, pd.NA)
    by_platform[f"Cost per conversion ({currency})"] = by_platform["spend"] / by_platform["conversions"].replace(0, pd.NA)
    if "revenue" in filtered and filtered["revenue"].notna().any():
        rev = filtered.groupby("platform", as_index=False)["revenue"].sum()
        by_platform = by_platform.merge(rev, on="platform")
        by_platform["ROI (%)"] = ((by_platform["revenue"]-by_platform["spend"])/by_platform["spend"]*100).where(by_platform["spend"] != 0)
    c1, c2 = st.columns(2)
    c1.plotly_chart(px.bar(by_platform, x="platform", y="spend", title=f"Spend by platform ({currency})"), width="stretch")
    c2.plotly_chart(px.bar(by_platform, x="platform", y="conversions", title="Conversions by platform"), width="stretch")
    st.dataframe(by_platform, width="stretch", hide_index=True)

with tab_campaign:
    st.subheader("Campaign details")
    search = st.text_input("Search campaign names")
    details = filtered.copy()
    if search:
        details = details[details["campaign"].astype(str).str.contains(search, case=False, na=False)]
    if details.empty:
        st.info("No campaigns match your search.")
    else:
        st.dataframe(details.sort_values("date", ascending=False), width="stretch", hide_index=True)
        st.download_button("Download filtered campaign data", details.to_csv(index=False).encode("utf-8"), "filtered_campaigns.csv", "text/csv")

with tab_time:
    st.subheader("Time-series exploration")
    metric_options = ["spend", "clicks", "conversions"]
    if "revenue" in filtered and filtered["revenue"].notna().any(): metric_options.append("revenue")
    metric_choice = st.selectbox("Metric", metric_options, format_func=lambda x: {"spend":f"Spend ({currency})","clicks":"Clicks","conversions":"Conversions","revenue":f"Revenue ({currency})"}[x])
    grain = st.radio("Time grouping", ["Daily", "Weekly", "Monthly"], horizontal=True)
    series = filtered.set_index("date").groupby("platform")[metric_choice].resample({"Daily":"D","Weekly":"W","Monthly":"MS"}[grain]).sum().reset_index()
    st.plotly_chart(px.line(series, x="date", y=metric_choice, color="platform", markers=True, title=f"{metric_choice.title()} by platform ({grain.lower()})"), width="stretch")
    total_series = filtered.set_index("date")[metric_choice].resample({"Daily":"D","Weekly":"W","Monthly":"MS"}[grain]).sum().reset_index()
    st.plotly_chart(px.area(total_series, x="date", y=metric_choice, title=f"Total {metric_choice.title()} over time"), width="stretch")

st.divider()
st.caption("Demo data is illustrative, not actual advertising results. Replace it with your campaign export for real analysis.")
