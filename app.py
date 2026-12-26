
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🌙",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("zippto_dashboard_data.csv")

df = load_data()

st.title("🌙 Zippto Night Owl Analytics")
st.markdown("### Business Performance Dashboard")
st.caption("Day vs Night | City Performance | Experiment Analysis")

st.sidebar.header("Dashboard Filters")

city = st.sidebar.selectbox(
    "City",
    ["All"] + sorted(df["city_clean"].dropna().unique().tolist())
)

hour = st.sidebar.selectbox(
    "Hour Band",
    ["All"] + sorted(df["hour_band"].dropna().unique().tolist())
)

week = st.sidebar.selectbox(
    "Week",
    ["All"] + sorted(df["week"].dropna().unique().tolist())
)

experiment = st.sidebar.selectbox(
    "Experiment Group",
    ["All"] + sorted(df["experiment_group"].dropna().unique().tolist())
)

if city != "All":
    df = df[df["city_clean"] == city]

if hour != "All":
    df = df[df["hour_band"] == hour]

if week != "All":
    df = df[df["week"] == week]

if experiment != "All":
    df = df[df["experiment_group"] == experiment]

st.subheader("Key Performance Indicators")

if df.empty:
    st.warning("No data available for selected filters.")
else:
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Orders", f"{len(df):,}")
    c2.metric("Total GMV", f"₹{df['gmv'].sum():,.2f}")
    c3.metric("Average Order Value", f"₹{df['gmv'].mean():,.2f}")
    c4.metric(
        "Contribution Margin / Order",
        f"₹{df['contribution_margin'].mean():,.2f}"
    )

    st.divider()

    city_data = df.groupby("city_clean", as_index=False).agg(
        orders=("order_id", "count")
    )

    st.plotly_chart(
        px.bar(city_data, x="city_clean", y="orders",
               title="Orders by City"),
        use_container_width=True
    )

    hour_data = df.groupby("hour_band", as_index=False).agg(
        orders=("order_id", "count"),
        margin=("contribution_margin", "mean")
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            px.bar(hour_data, x="hour_band", y="orders",
                   title="Day vs Night Orders"),
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            px.bar(hour_data, x="hour_band", y="margin",
                   title="Day vs Night Contribution Margin"),
            use_container_width=True
        )

    week_data = df.groupby("week", as_index=False).agg(
        orders=("order_id", "count")
    )

    st.plotly_chart(
        px.line(week_data, x="week", y="orders",
                markers=True, title="Weekly Order Trend"),
        use_container_width=True
    )

    experiment_data = df.groupby(
        "experiment_group", as_index=False
    ).agg(
        orders=("order_id", "count"),
        margin=("contribution_margin", "mean")
    )

    st.plotly_chart(
        px.bar(experiment_data, x="experiment_group", y="margin",
               title="Contribution Margin by Experiment Group"),
        use_container_width=True
    )

st.caption("Zippto Night Owl Business Analytics | Created by Manish Gahane")
