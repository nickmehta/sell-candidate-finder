import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sell Candidate Finder",
    page_icon="📉",
    layout="wide"
)

df = pd.read_csv("sell_candidates.csv")

st.title("📉 Sell Candidate Finder")
st.info(
    """
    This application identifies stocks that may be at risk of future
    underperformance using Scaled Total Accruals (STA) and revenue
    deterioration metrics. Higher sell scores indicate greater risk.
    """
)

st.markdown(
    """
    Identify stocks with characteristics associated with future underperformance.
    """
)

# ======================
# DASHBOARD METRICS
# ======================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Companies Screened",
    len(df)
)

col2.metric(
    "Top Candidates",
    20
)

col3.metric(
    "Portfolio Return",
    "-6.17%"
)

col4.metric(
    "SPY Return",
    "3.18%"
)

st.divider()

# ======================
# FILTER
# ======================

if "sector" in df.columns:

    sectors = (
        ["All"] +
        sorted(
            df["sector"]
            .dropna()
            .unique()
            .tolist()
        )
    )

    selected_sector = st.selectbox(
        "Sector",
        sectors
    )

    if selected_sector != "All":
        df = df[
            df["sector"] == selected_sector
        ]

# ======================
# TOP 10 CHART
# ======================

top10 = (
    df.sort_values(
        "sell_score",
        ascending=False
    )
    .head(10)
)

fig = px.bar(
    top10,
    x="ticker",
    y="sell_score",
    color="sell_score",
    title="Top 10 Sell Candidates"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ======================
# TABLE
# ======================

st.subheader("Top Sell Candidates")

cols = [
    "ticker",
    "name",
    "sell_score",
    "STA",
    "revenue_growth"
]

ranked = (
    df[cols]
    .sort_values(
        "sell_score",
        ascending=False
    )
    .reset_index(drop=True)
)

ranked.index = ranked.index + 1

st.dataframe(
    ranked,
    use_container_width=True
)

# ======================
# COMPANY ANALYSIS
# ======================

st.divider()

st.subheader("Company Analysis")

st.image(
    "backtest_chart.png",
    caption="Sell Portfolio vs SPY"
)


ticker = st.selectbox(
    "Select a Company",
    df["ticker"]
)

row = df[
    df["ticker"] == ticker
].iloc[0]

st.write(f"### {row['name']}")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Sell Score",
    round(row["sell_score"], 3)
)

c2.metric(
    "STA",
    round(row["STA"], 3)
)

c3.metric(
    "Revenue Growth",
    f"{row['revenue_growth']:.2%}"
)

# ======================
# BACKTEST RESULTS
# ======================

st.divider()

st.subheader("Strategy Backtest")

b1, b2, b3 = st.columns(3)

b1.metric(
    "Portfolio Return",
    "-6.17%"
)

b2.metric(
    "SPY Return",
    "3.18%"
)

b3.metric(
    "Relative Performance",
    "-9.35%"
)

st.success(
    "The sell portfolio underperformed SPY by 9.35 percentage points over the test period."
)
