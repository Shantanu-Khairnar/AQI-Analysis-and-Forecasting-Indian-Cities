import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
from pathlib import Path

st.set_page_config(
    page_title="AQI Analysis & Forecasting",
    page_icon="🌍",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
CITIES = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]


# ---------------- theme (light brown + rounded corners) ----------------

BROWN = ["#A47551", "#D9B48F", "#7B5035", "#C9A27E", "#8C6A4F", "#E8D2B5"]

layout_style = dict(
    colorway=BROWN,
    paper_bgcolor="#FFFDF9",
    plot_bgcolor="#FFFDF9",
    font=dict(color="#4A3426", family="Segoe UI, sans-serif"),
    title=dict(font=dict(size=18, color="#5C3D2E")),
    xaxis=dict(gridcolor="#EADBC8", linecolor="#C9A27E", zerolinecolor="#EADBC8"),
    yaxis=dict(gridcolor="#EADBC8", linecolor="#C9A27E", zerolinecolor="#EADBC8"),
    legend=dict(bgcolor="rgba(0,0,0,0)"),
    margin=dict(t=60, l=40, r=20, b=40),
)

# rounded bar tops only work on newer plotly versions, so try it safely
try:
    pio.templates["brown"] = go.layout.Template(
        layout=dict(**layout_style, barcornerradius=8)
    )
except Exception:
    pio.templates["brown"] = go.layout.Template(layout=layout_style)

pio.templates.default = "brown"

# make streamlit use our plotly colours instead of its own theme
_old_plotly_chart = st.plotly_chart


def plotly_chart_brown(fig, *args, **kwargs):
    kwargs.setdefault("theme", None)
    return _old_plotly_chart(fig, *args, **kwargs)


st.plotly_chart = plotly_chart_brown

st.markdown("""
<style>
.stApp { background-color: #FBF6F0; color: #4A3426; }

section[data-testid="stSidebar"] {
    background-color: #F1E4D3;
    border-right: 1px solid #DCC3A3;
    border-radius: 0 28px 28px 0;
}

h1, h2, h3, h4 { color: #5C3D2E !important; }
h2 { border-bottom: 2px solid #E0C9AB; padding-bottom: 6px; }
hr { border-color: #E0C9AB !important; }

/* metric cards */
div[data-testid="stMetric"] {
    background: #FFFDF9;
    border: 1px solid #E0C9AB;
    border-left: 6px solid #A47551;
    border-radius: 18px;
    padding: 14px 18px;
    box-shadow: 0 3px 10px rgba(120, 80, 50, 0.10);
}
div[data-testid="stMetricLabel"] { color: #8C6A4F; }
div[data-testid="stMetricValue"] { color: #5C3D2E; }

/* chart boxes */
div[data-testid="stPlotlyChart"] {
    background: #FFFDF9;
    border: 1px solid #E0C9AB;
    border-radius: 20px;
    padding: 10px;
    overflow: hidden;
    box-shadow: 0 3px 10px rgba(120, 80, 50, 0.08);
}

/* tables */
div[data-testid="stDataFrame"] {
    border: 1px solid #E0C9AB;
    border-radius: 18px;
    overflow: hidden;
}

/* info / success / warning boxes */
div[data-testid="stAlert"] {
    background-color: #F5E9DA;
    color: #4A3426;
    border: 1px solid #E0C9AB;
    border-radius: 18px;
}

/* dropdown and buttons */
div[data-baseweb="select"] > div {
    background-color: #FFFDF9;
    border-color: #C9A27E;
    border-radius: 14px;
}
.stButton > button {
    border-radius: 14px;
    border: 1px solid #C9A27E;
    background: #F5E9DA;
    color: #4A3426;
}
</style>
""", unsafe_allow_html=True)


# ---------------- loading data ----------------

@st.cache_data
def load_data():
    hist_path = BASE_DIR / "data/processed/monthly_aqi_timeseries.csv"
    comp_path = BASE_DIR / "outputs/predictions/model_comparison.csv"

    hist = pd.read_csv(hist_path)
    comp = pd.read_csv(comp_path)

    hist["Month"] = pd.to_datetime(hist["Month"])
    return hist, comp


@st.cache_data
def load_forecast(city):
    path = (
        BASE_DIR
        / f"outputs/predictions/final_forecasts/{city.lower()}_forecast_2024_2028.csv"
    )
    df = pd.read_csv(path)
    df["Month"] = pd.to_datetime(df["Month"])
    return df


def get_aqi_category(aqi):
    if pd.isna(aqi):
        return "Unavailable"
    elif aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"


try:
    historical_data, comparison_data = load_data()
except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# ---------------- sidebar ----------------

st.sidebar.title("🌍 AQI Dashboard")

selected_city = st.sidebar.selectbox("Select City", CITIES)

st.sidebar.divider()

st.sidebar.markdown(
    """
    **Project Information**

    - Historical data: 2015–2023
    - Forecast period: 2024–2028
    - Models: ARIMA and Prophet
    - Forecast interval: 95%
    """
)


# ---------------- header ----------------

st.title("🌍 Air Quality Index Analysis & Forecasting")

st.markdown(
    "### Historical AQI Analysis and Future Forecasting "
    "for Four Indian Cities"
)

st.info(
    "Historical observations in this project end in December 2023. "
    "Values from January 2024 onward are model-generated forecasts, "
    "not actual observed measurements."
)

st.divider()


# ---------------- data for the selected city ----------------

city_history = historical_data[
    historical_data["City Cleaned"].str.lower() == selected_city.lower()
].copy()

city_history = city_history.dropna(subset=["AQI_Mean"])
city_history = city_history.sort_values("Month")

if city_history.empty:
    st.warning("No historical data available for this city.")
    st.stop()

try:
    city_forecast = load_forecast(selected_city)
except Exception as error:
    st.error(f"Unable to load forecast: {error}")
    st.stop()

# some csv files have the "_Bounded" columns and some dont
forecast_column = (
    "Predicted_AQI_Bounded"
    if "Predicted_AQI_Bounded" in city_forecast.columns
    else "Predicted_AQI"
)
lower_column = (
    "Lower_95_CI_Bounded"
    if "Lower_95_CI_Bounded" in city_forecast.columns
    else "Lower_95_CI"
)
upper_column = (
    "Upper_95_CI_Bounded"
    if "Upper_95_CI_Bounded" in city_forecast.columns
    else "Upper_95_CI"
)


# ---------------- overview ----------------

st.header(f"📍 {selected_city} - AQI Overview")

latest_aqi = city_history.iloc[-1]["AQI_Mean"]
average_aqi = city_history["AQI_Mean"].mean()

forecast_2027_2028 = city_forecast[
    city_forecast["Month"].dt.year.isin([2027, 2028])
]
future_average = forecast_2027_2028[forecast_column].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Latest Historical AQI", f"{latest_aqi:.2f}")
col2.metric("Historical Average AQI", f"{average_aqi:.2f}")
col3.metric("2027–2028 Forecast Average", f"{future_average:.2f}")
col4.metric("Latest AQI Category", get_aqi_category(latest_aqi))

st.divider()


# ---------------- historical trend ----------------

st.header("📈 Historical AQI Trend")

historical_fig = go.Figure()

historical_fig.add_trace(
    go.Scatter(
        x=city_history["Month"],
        y=city_history["AQI_Mean"],
        mode="lines",
        name="Historical AQI",
        line=dict(width=2, shape="spline", smoothing=0.6)
    )
)

historical_fig.update_layout(
    title=f"Monthly Historical AQI - {selected_city}",
    xaxis_title="Month",
    yaxis_title="Average AQI",
    hovermode="x unified",
    height=450
)

st.plotly_chart(historical_fig, use_container_width=True)

st.divider()


# ---------------- forecast ----------------

st.header("🔮 AQI Forecast: 2024–2028")

forecast_fig = go.Figure()

forecast_fig.add_trace(
    go.Scatter(
        x=city_forecast["Month"],
        y=city_forecast[lower_column],
        mode="lines",
        line=dict(width=0),
        showlegend=False,
        name="Lower Interval"
    )
)

forecast_fig.add_trace(
    go.Scatter(
        x=city_forecast["Month"],
        y=city_forecast[upper_column],
        mode="lines",
        line=dict(width=0),
        fill="tonexty",
        fillcolor="rgba(164,117,81,0.25)",
        name="95% Prediction Interval"
    )
)

forecast_fig.add_trace(
    go.Scatter(
        x=city_forecast["Month"],
        y=city_forecast[forecast_column],
        mode="lines",
        name="Prophet Forecast",
        line=dict(width=3, dash="dash", shape="spline", smoothing=0.6)
    )
)

forecast_fig.add_vline(
    x=pd.Timestamp("2024-01-01"),
    line_dash="dot",
    annotation_text="Forecast Start"
)

forecast_fig.update_layout(
    title=f"Future AQI Forecast - {selected_city}",
    xaxis_title="Month",
    yaxis_title="Predicted AQI",
    hovermode="x unified",
    height=500
)

st.plotly_chart(forecast_fig, use_container_width=True)

st.caption(
    "Shaded region represents the model's 95% prediction interval. "
    "Forecasts are estimates and become more uncertain over longer horizons."
)

st.divider()


# ---------------- arima vs prophet for the selected city ----------------

st.header("🤖 ARIMA vs Prophet - Model Comparison")

city_model_result = comparison_data[
    comparison_data["City"].str.lower() == selected_city.lower()
]

if not city_model_result.empty:

    result = city_model_result.iloc[0]

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("ARIMA")
        st.metric("MAE", f"{result['MAE_ARIMA']:.2f}")
        st.metric("RMSE", f"{result['RMSE_ARIMA']:.2f}")
        st.metric("MAPE", f"{result['MAPE_Percent_ARIMA']:.2f}%")

    with col2:
        st.subheader("Prophet")
        st.metric("MAE", f"{result['MAE_Prophet']:.2f}")
        st.metric("RMSE", f"{result['RMSE_Prophet']:.2f}")
        st.metric("MAPE", f"{result['MAPE_Percent_Prophet']:.2f}%")

    st.success(f"Selected model in this comparison: {result['Better_Model']}")

    st.caption("Performance is based on one chronological test split.")

else:
    st.warning(f"No model comparison results available for {selected_city}.")

st.divider()


# ---------------- model performance, all cities ----------------

st.header("📊 Model Performance Analysis - All Four Cities")

required_columns = [
    "City",
    "MAE_ARIMA",
    "MAE_Prophet",
    "RMSE_ARIMA",
    "RMSE_Prophet",
    "MAPE_Percent_ARIMA",
    "MAPE_Percent_Prophet",
    "Better_Model"
]

missing_columns = [
    c for c in required_columns if c not in comparison_data.columns
]

if missing_columns:

    st.warning(
        "Model performance analysis cannot be displayed. "
        f"Missing columns: {', '.join(missing_columns)}"
    )

else:

    performance_data = comparison_data.copy()
    performance_data["City"] = performance_data["City"].astype(str)
    performance_data = performance_data.sort_values("City")

    st.write(
        "The following charts compare ARIMA and Prophet using "
        "MAE, RMSE and MAPE on the same chronological test split."
    )

    # MAE chart
    mae_fig = go.Figure()
    mae_fig.add_trace(go.Bar(
        x=performance_data["City"],
        y=performance_data["MAE_ARIMA"],
        name="ARIMA"
    ))
    mae_fig.add_trace(go.Bar(
        x=performance_data["City"],
        y=performance_data["MAE_Prophet"],
        name="Prophet"
    ))
    mae_fig.update_layout(
        title="Mean Absolute Error (MAE) - Lower is Better",
        xaxis_title="City",
        yaxis_title="MAE",
        barmode="group",
        height=420
    )
    st.plotly_chart(mae_fig, use_container_width=True)

    # RMSE chart
    rmse_fig = go.Figure()
    rmse_fig.add_trace(go.Bar(
        x=performance_data["City"],
        y=performance_data["RMSE_ARIMA"],
        name="ARIMA"
    ))
    rmse_fig.add_trace(go.Bar(
        x=performance_data["City"],
        y=performance_data["RMSE_Prophet"],
        name="Prophet"
    ))
    rmse_fig.update_layout(
        title="Root Mean Squared Error (RMSE) - Lower is Better",
        xaxis_title="City",
        yaxis_title="RMSE",
        barmode="group",
        height=420
    )
    st.plotly_chart(rmse_fig, use_container_width=True)

    # MAPE chart
    mape_fig = go.Figure()
    mape_fig.add_trace(go.Bar(
        x=performance_data["City"],
        y=performance_data["MAPE_Percent_ARIMA"],
        name="ARIMA"
    ))
    mape_fig.add_trace(go.Bar(
        x=performance_data["City"],
        y=performance_data["MAPE_Percent_Prophet"],
        name="Prophet"
    ))
    mape_fig.update_layout(
        title="Mean Absolute Percentage Error (MAPE) - Lower is Better",
        xaxis_title="City",
        yaxis_title="MAPE (%)",
        barmode="group",
        height=420
    )
    st.plotly_chart(mape_fig, use_container_width=True)

    st.subheader("Model Selection Summary")

    model_counts = (
        performance_data["Better_Model"]
        .value_counts()
        .rename_axis("Selected Model")
        .reset_index(name="Number of Cities")
    )

    st.dataframe(
        performance_data[required_columns].round(2),
        use_container_width=True,
        hide_index=True
    )

    st.dataframe(
        model_counts,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Lower MAE, RMSE and MAPE indicate smaller forecast errors. "
        "These results describe this project's single chronological "
        "holdout test period."
    )

st.divider()


# ---------------- forecast uncertainty ----------------

st.header("📉 Forecast Uncertainty Analysis")

st.write("Wider 95% prediction intervals indicate greater forecast uncertainty.")

uncertainty_city_data = []
all_city_uncertainty = []

for city_name in CITIES:

    try:
        unc_forecast = load_forecast(city_name)

        pred_c = (
            "Predicted_AQI_Bounded"
            if "Predicted_AQI_Bounded" in unc_forecast.columns
            else "Predicted_AQI"
        )
        low_c = (
            "Lower_95_CI_Bounded"
            if "Lower_95_CI_Bounded" in unc_forecast.columns
            else "Lower_95_CI"
        )
        up_c = (
            "Upper_95_CI_Bounded"
            if "Upper_95_CI_Bounded" in unc_forecast.columns
            else "Upper_95_CI"
        )

        unc = unc_forecast.copy()

        unc["Interval_Width"] = unc[up_c] - unc[low_c]

        unc["Interval_Width_Percent"] = (
            unc["Interval_Width"]
            / unc[pred_c].abs().replace(0, pd.NA)
            * 100
        )

        unc["Year"] = unc["Month"].dt.year
        unc = unc[unc["Year"].between(2024, 2028)]

        yearly_unc = (
            unc.groupby("Year")
            .agg(
                Average_Interval_Width=("Interval_Width", "mean"),
                Average_Relative_Width_Percent=("Interval_Width_Percent", "mean")
            )
            .reset_index()
        )

        for _, row in yearly_unc.iterrows():
            all_city_uncertainty.append({
                "City": city_name,
                "Year": int(row["Year"]),
                "Average 95% Interval Width": row["Average_Interval_Width"],
                "Average Relative Interval Width (%)": row["Average_Relative_Width_Percent"]
            })

        uncertainty_city_data.append({
            "City": city_name,
            "Average 95% Interval Width": unc["Interval_Width"].mean(),
            "Average Relative Interval Width (%)": unc["Interval_Width_Percent"].mean()
        })

    except Exception as error:
        st.warning(f"Could not load uncertainty data for {city_name}: {error}")


if uncertainty_city_data:

    uncertainty_summary = pd.DataFrame(uncertainty_city_data)
    uncertainty_yearly_summary = pd.DataFrame(all_city_uncertainty)

    st.subheader(f"{selected_city} - Uncertainty Overview")

    selected_uncertainty = uncertainty_summary[
        uncertainty_summary["City"] == selected_city
    ]

    if not selected_uncertainty.empty:

        selected_width = selected_uncertainty.iloc[0]["Average 95% Interval Width"]
        selected_relative_width = selected_uncertainty.iloc[0][
            "Average Relative Interval Width (%)"
        ]

        m1, m2 = st.columns(2)
        m1.metric("Average 95% Interval Width", f"{selected_width:.2f}")
        m2.metric("Average Relative Interval Width", f"{selected_relative_width:.2f}%")

    # four city comparison
    st.subheader("Average Prediction Interval Width - Four Cities")

    uncertainty_bar = go.Figure()
    uncertainty_bar.add_trace(
        go.Bar(
            x=uncertainty_summary["City"],
            y=uncertainty_summary["Average 95% Interval Width"],
            text=uncertainty_summary["Average 95% Interval Width"].round(2),
            textposition="outside",
            name="95% Interval Width"
        )
    )
    uncertainty_bar.update_layout(
        title="Average 95% Prediction Interval Width (2024–2028)",
        xaxis_title="City",
        yaxis_title="Average Interval Width (AQI points)",
        height=420,
        showlegend=False
    )
    st.plotly_chart(uncertainty_bar, use_container_width=True)

    # year wise
    st.subheader(f"Year-wise Forecast Uncertainty - {selected_city}")

    selected_yearly_uncertainty = uncertainty_yearly_summary[
        uncertainty_yearly_summary["City"] == selected_city
    ].sort_values("Year")

    if not selected_yearly_uncertainty.empty:

        yearly_uncertainty_fig = go.Figure()
        yearly_uncertainty_fig.add_trace(
            go.Scatter(
                x=selected_yearly_uncertainty["Year"],
                y=selected_yearly_uncertainty["Average 95% Interval Width"],
                mode="lines+markers+text",
                text=selected_yearly_uncertainty["Average 95% Interval Width"].round(2),
                textposition="top center",
                name="Average Interval Width",
                line=dict(shape="spline", smoothing=0.6)
            )
        )
        yearly_uncertainty_fig.update_layout(
            title=f"Year-wise 95% Interval Width - {selected_city}",
            xaxis_title="Year",
            yaxis_title="Average Interval Width (AQI points)",
            xaxis=dict(tickmode="linear", dtick=1),
            height=420
        )
        st.plotly_chart(yearly_uncertainty_fig, use_container_width=True)

    st.subheader("Four-City Uncertainty Summary")

    st.dataframe(
        uncertainty_summary.sort_values(
            "Average 95% Interval Width", ascending=False
        ).round(2),
        use_container_width=True,
        hide_index=True
    )

    highest_uncertainty_city = uncertainty_summary.loc[
        uncertainty_summary["Average 95% Interval Width"].idxmax(), "City"
    ]

    st.info(
        f"{highest_uncertainty_city} has the widest average 95% "
        "prediction interval among the four cities. This indicates "
        "a wider model uncertainty range, not necessarily higher pollution."
    )

    st.caption(
        "Interval width = Upper prediction limit - Lower prediction limit. "
        "These intervals represent model uncertainty, not guaranteed "
        "future AQI measurements."
    )

else:
    st.warning(
        "Uncertainty analysis could not be generated. "
        "Check the forecast CSV files."
    )

st.divider()


# ---------------- insights and recommendations ----------------

st.header("💡 City-wise Insights & Recommendations")

st.write(
    "This section combines historical AQI averages, forecast estimates "
    "and forecast uncertainty to present city-level observations."
)

city_insights = []

for city_name in CITIES:

    city_data = historical_data[
        historical_data["City Cleaned"].str.lower() == city_name.lower()
    ].dropna(subset=["AQI_Mean"])

    if city_data.empty:
        continue

    historical_average = city_data["AQI_Mean"].mean()

    try:
        f_data = load_forecast(city_name)

        f_2027_2028 = f_data[f_data["Month"].dt.year.isin([2027, 2028])]

        p_col = (
            "Predicted_AQI_Bounded"
            if "Predicted_AQI_Bounded" in f_data.columns
            else "Predicted_AQI"
        )
        l_col = (
            "Lower_95_CI_Bounded"
            if "Lower_95_CI_Bounded" in f_data.columns
            else "Lower_95_CI"
        )
        h_col = (
            "Upper_95_CI_Bounded"
            if "Upper_95_CI_Bounded" in f_data.columns
            else "Upper_95_CI"
        )

        future_average_city = f_2027_2028[p_col].mean()
        interval_width_city = (f_2027_2028[h_col] - f_2027_2028[l_col]).mean()

    except Exception:
        future_average_city = float("nan")
        interval_width_city = float("nan")

    city_insights.append({
        "City": city_name,
        "Historical Average AQI": historical_average,
        "Historical AQI Category": get_aqi_category(historical_average),
        "2027–2028 Forecast Average": future_average_city,
        "Average 95% Interval Width": interval_width_city
    })


insights_df = pd.DataFrame(city_insights)

if not insights_df.empty:

    st.subheader("Four-City Environmental Overview")

    st.dataframe(
        insights_df.round(2),
        use_container_width=True,
        hide_index=True
    )

    highest_historical_city = insights_df.loc[
        insights_df["Historical Average AQI"].idxmax()
    ]
    lowest_historical_city = insights_df.loc[
        insights_df["Historical Average AQI"].idxmin()
    ]

    insight_col1, insight_col2 = st.columns(2)

    insight_col1.metric(
        "Highest Historical Average AQI",
        highest_historical_city["City"],
        f"{highest_historical_city['Historical Average AQI']:.2f}"
    )

    insight_col2.metric(
        "Lowest Historical Average AQI",
        lowest_historical_city["City"],
        f"{lowest_historical_city['Historical Average AQI']:.2f}"
    )

    st.divider()

    st.subheader(f"📍 Insights for {selected_city}")

    selected_insight = insights_df[insights_df["City"] == selected_city]

    if not selected_insight.empty:

        insight = selected_insight.iloc[0]

        st.markdown(
            f"""
            **Historical AQI:** {insight['Historical Average AQI']:.2f}

            **Historical AQI Category:** {insight['Historical AQI Category']}

            **2027–2028 Forecast Average:** {insight['2027–2028 Forecast Average']:.2f}

            **Average 95% Prediction Interval Width:** {insight['Average 95% Interval Width']:.2f}
            """
        )

        st.subheader("Suggested Air Quality Management Actions")

        category = insight["Historical AQI Category"]

        if category in ["Very Poor", "Severe"]:
            recommendations = [
                "Prioritize monitoring of air quality during high-pollution periods.",
                "Review traffic congestion and vehicle-emission management measures.",
                "Strengthen dust-control practices at construction sites and roads.",
                "Encourage public awareness about reducing exposure during poor-air-quality periods."
            ]

        elif category == "Poor":
            recommendations = [
                "Improve road-dust management and regular road cleaning.",
                "Monitor construction-related dust and enforce applicable controls.",
                "Encourage public transport and cleaner mobility options.",
                "Review local emission sources using additional monitoring data."
            ]

        elif category == "Moderate":
            recommendations = [
                "Continue regular AQI monitoring and seasonal trend assessment.",
                "Promote public transport, carpooling and cleaner mobility.",
                "Maintain construction-dust control and waste-management practices.",
                "Track changes in AQI to identify periods needing additional intervention."
            ]

        elif category == "Satisfactory":
            recommendations = [
                "Maintain existing air-quality monitoring practices.",
                "Promote cleaner transport and energy-use practices.",
                "Continue dust-control and waste-management activities.",
                "Monitor seasonal AQI changes to prevent deterioration."
            ]

        else:
            recommendations = [
                "Continue routine air-quality monitoring.",
                "Maintain existing pollution-prevention practices.",
                "Review long-term trends to identify emerging pollution concerns."
            ]

        for rec in recommendations:
            st.markdown(f"- {rec}")

        st.caption(
            "Recommendations are general planning suggestions based on "
            "historical average AQI category. They are not source-specific "
            "policy findings or medical advice."
        )

    st.subheader("Forecast Interpretation")

    if not pd.isna(insight["2027–2028 Forecast Average"]):

        forecast_category = get_aqi_category(
            insight["2027–2028 Forecast Average"]
        )

        st.write(
            f"The model estimates an average AQI of "
            f"**{insight['2027–2028 Forecast Average']:.2f}** "
            f"for {selected_city} during 2027–2028. "
            f"This falls in the **{forecast_category}** category "
            "when the average is classified using AQI thresholds."
        )

        st.write(
            "This is a model-generated estimate and should not be "
            "interpreted as a guaranteed future outcome."
        )

else:
    st.warning("City-wise insights could not be generated from the available data.")

st.divider()


# ---------------- four city comparison ----------------

st.header("🏙️ Four-City AQI Comparison")

city_comparison = (
    historical_data
    .dropna(subset=["AQI_Mean"])
    .groupby("City Cleaned")["AQI_Mean"]
    .mean()
    .reset_index()
    .sort_values("AQI_Mean", ascending=False)
)

city_comparison.columns = ["City", "Historical Average AQI"]

comparison_fig = go.Figure()
comparison_fig.add_trace(
    go.Bar(
        x=city_comparison["City"],
        y=city_comparison["Historical Average AQI"],
        text=city_comparison["Historical Average AQI"].round(2),
        textposition="outside"
    )
)
comparison_fig.update_layout(
    title="Historical Average AQI Comparison Across Four Cities",
    xaxis_title="City",
    yaxis_title="Average AQI",
    height=450,
    showlegend=False
)

st.plotly_chart(comparison_fig, use_container_width=True)

st.subheader("City-wise Historical AQI Summary")

st.dataframe(
    city_comparison.round(2),
    use_container_width=True,
    hide_index=True
)

st.divider()


# ---------------- category distribution ----------------

st.header("📊 AQI Category Distribution")

category_data = city_history.copy()
category_data["AQI Category"] = category_data["AQI_Mean"].apply(get_aqi_category)

category_order = [
    "Good",
    "Satisfactory",
    "Moderate",
    "Poor",
    "Very Poor",
    "Severe"
]

category_counts = (
    category_data["AQI Category"]
    .value_counts()
    .reindex(category_order, fill_value=0)
    .reset_index()
)

category_counts.columns = ["AQI Category", "Number of Months"]

category_fig = go.Figure()
category_fig.add_trace(
    go.Bar(
        x=category_counts["AQI Category"],
        y=category_counts["Number of Months"],
        text=category_counts["Number of Months"],
        textposition="outside"
    )
)
category_fig.update_layout(
    title=f"Monthly AQI Category Distribution - {selected_city}",
    xaxis_title="AQI Category",
    yaxis_title="Number of Months",
    height=450,
    showlegend=False
)

st.plotly_chart(category_fig, use_container_width=True)

st.subheader("Category-wise Monthly Summary")

st.dataframe(
    category_counts,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Categories are assigned to monthly average AQI values, "
    "not individual daily readings."
)

st.divider()


# ---------------- year wise analysis ----------------

st.header("📅 Year-wise AQI Analysis")

st.write(
    f"Yearly average AQI for {selected_city}, "
    "calculated from available monthly observations."
)

yearly_data = city_history.copy()
yearly_data["Year"] = yearly_data["Month"].dt.year

yearly_summary = (
    yearly_data
    .groupby("Year")
    .agg(
        Yearly_Average_AQI=("AQI_Mean", "mean"),
        Available_Months=("AQI_Mean", "count")
    )
    .reset_index()
)

yearly_summary["AQI Category"] = (
    yearly_summary["Yearly_Average_AQI"].apply(get_aqi_category)
)

yearly_fig = go.Figure()
yearly_fig.add_trace(
    go.Scatter(
        x=yearly_summary["Year"],
        y=yearly_summary["Yearly_Average_AQI"],
        mode="lines+markers+text",
        text=yearly_summary["Yearly_Average_AQI"].round(2),
        textposition="top center",
        name="Yearly Average AQI",
        line=dict(width=3, shape="spline", smoothing=0.6)
    )
)
yearly_fig.update_layout(
    title=f"Yearly Average AQI Trend - {selected_city}",
    xaxis_title="Year",
    yaxis_title="Yearly Average AQI",
    xaxis=dict(tickmode="linear", dtick=1),
    hovermode="x unified",
    height=450
)

st.plotly_chart(yearly_fig, use_container_width=True)

st.subheader("Year-wise AQI Summary")

st.dataframe(
    yearly_summary.round(2),
    use_container_width=True,
    hide_index=True
)

if not yearly_summary.empty:

    highest_year = yearly_summary.loc[
        yearly_summary["Yearly_Average_AQI"].idxmax()
    ]
    lowest_year = yearly_summary.loc[
        yearly_summary["Yearly_Average_AQI"].idxmin()
    ]

    col1, col2 = st.columns(2)

    col1.metric(
        "Highest AQI Year",
        int(highest_year["Year"]),
        f"{highest_year['Yearly_Average_AQI']:.2f}"
    )

    col2.metric(
        "Lowest AQI Year",
        int(lowest_year["Year"]),
        f"{lowest_year['Yearly_Average_AQI']:.2f}"
    )

st.caption(
    "Yearly averages are calculated from available monthly AQI means. "
    "Years with fewer available months should be interpreted cautiously."
)

st.divider()


# ---------------- forecast table ----------------

st.header("📋 Forecast Data Table")

display_forecast = city_forecast[
    ["Month", forecast_column, lower_column, upper_column]
].copy()

display_forecast.columns = [
    "Month",
    "Predicted AQI",
    "Lower 95% Interval",
    "Upper 95% Interval"
]

st.dataframe(
    display_forecast,
    use_container_width=True,
    hide_index=True
)


# ---------------- footer ----------------

st.divider()

st.markdown(
    """
    **AQI Analysis & Forecasting Project**

    Developed using Python, Pandas, Plotly and Streamlit.

    Historical data source: India AQI Bulletins (2015–2023).

    Forecasts are statistical estimates, not actual measurements
    or guaranteed future AQI values.
    """
)






