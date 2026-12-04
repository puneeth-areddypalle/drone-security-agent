
import json
import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st


DATABASE_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "drone_security.db"
)

if not DATABASE_PATH.exists():
    from data.simulated_data import get_all_observations
    from modules.analysis_agent import SecurityAnalystAgent
    from modules.alert_engine import AlertEngine
    from modules.database_manager import DatabaseManager

    observations = get_all_observations()

    agent = SecurityAnalystAgent()
    events = agent.analyze_all(observations)

    alert_engine = AlertEngine()
    alerts = alert_engine.analyze_events(events)

    database = DatabaseManager()

    for observation in observations:
        database.save_frame(observation)
        database.save_telemetry(observation)

    for event in events:
        database.save_event(event)

    for alert in alerts:
        database.save_alert(alert)

    database.close()


st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🛡️",
    layout="wide"
)


def load_data(table_name):
    if not DATABASE_PATH.exists():
        return pd.DataFrame()

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        data = pd.read_sql_query(
            f"SELECT * FROM {table_name}",
            connection
        )
    finally:
        connection.close()

    return data


st.title("Drone Security Analyst Agent")
st.caption("AI-powered property monitoring and security analysis")

if not DATABASE_PATH.exists():
    st.warning("Database not found. Run Step 6 first.")
    st.stop()


frames = load_data("frames")
events = load_data("events")
alerts = load_data("alerts")
telemetry = load_data("telemetry")


total_frames = len(frames)
total_events = len(events)
total_alerts = len(alerts)

high_alerts = (
    len(alerts[alerts["severity"] == "HIGH"])
    if not alerts.empty
    else 0
)


col1, col2, col3, col4 = st.columns(4)

col1.metric("Frames Processed", total_frames)
col2.metric("Events Recorded", total_events)
col3.metric("Security Alerts", total_alerts)
col4.metric("High Severity", high_alerts)


st.divider()


tab1, tab2, tab3, tab4 = st.tabs([
    "Event Logs",
    "Security Alerts",
    "Frame Search",
    "Drone Telemetry"
])


with tab1:
    st.subheader("Detected Events")

    if events.empty:
        st.info("No events available.")
    else:
        event_view = events.copy()

        event_view["objects"] = event_view["objects"].apply(
            lambda value: ", ".join(json.loads(value))
        )

        st.dataframe(
            event_view,
            use_container_width=True,
            hide_index=True
        )


with tab2:
    st.subheader("Security Alerts")

    if alerts.empty:
        st.success("No security alerts recorded.")
    else:
        severity_filter = st.selectbox(
            "Filter by severity",
            ["ALL", "HIGH", "MEDIUM", "LOW"]
        )

        filtered_alerts = alerts.copy()

        if severity_filter != "ALL":
            filtered_alerts = filtered_alerts[
                filtered_alerts["severity"] == severity_filter
            ]

        st.dataframe(
            filtered_alerts,
            use_container_width=True,
            hide_index=True
        )


with tab3:
    st.subheader("Search Indexed Frames")

    search_type = st.selectbox(
        "Search by",
        ["Object", "Location"]
    )

    search_value = st.text_input(
        "Enter object or location",
        placeholder="Example: truck or Main Gate"
    )

    if search_value:
        if search_type == "Object":
            matching_frames = frames[
                frames["objects"].str.contains(
                    search_value,
                    case=False,
                    regex=False
                )
            ]
        else:
            matching_frames = frames[
                frames["location"].str.contains(
                    search_value,
                    case=False,
                    regex=False
                )
            ]

        st.write(
            f"Matching frames: {len(matching_frames)}"
        )

        st.dataframe(
            matching_frames,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Enter a search term to find indexed frames.")


with tab4:
    st.subheader("Drone Telemetry")

    if telemetry.empty:
        st.info("No telemetry data available.")
    else:
        st.dataframe(
            telemetry,
            use_container_width=True,
            hide_index=True
        )

        if {"latitude", "longitude"}.issubset(
            telemetry.columns
        ):
            st.map(
                telemetry.rename(
                    columns={
                        "latitude": "lat",
                        "longitude": "lon"
                    }
                )
            )


st.divider()

st.caption(
    "Prototype uses simulated drone observations and "
    "rule-based security alerts."
)
