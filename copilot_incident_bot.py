import streamlit as st
import pandas as pd
import numpy as np
import random
from datetime import datetime
import plotly.express as px
import time

st.set_page_config(page_title="Incident Copilot", layout="wide")

# --------- Session State Setup ---------
if 'incidents' not in st.session_state:
    st.session_state.incidents = pd.DataFrame(columns=["Timestamp", "Queue", "Issue", "Status"])
if 'last_refresh' not in st.session_state:
    st.session_state.last_refresh = time.time()

# --------- Constants ---------
queues = ["MQ1", "MQ2", "MQ3", "MQ4", "MQ5"]
issues = ["High Queue Depth", "Connection Lost", "Auth Failure", "Unknown Error", "Disk Full"]
statuses = ["Open", "Investigating", "Resolved"]

# --------- Generate Mock Incidents ---------
def generate_new_incidents(n=5):
    new_data = []
    for _ in range(n):
        new_data.append({
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Queue": random.choice(queues),
            "Issue": random.choice(issues),
            "Status": random.choice(statuses)
        })
    return pd.DataFrame(new_data)

# --------- Add New Incidents ---------
def refresh_incidents():
    new_incidents = generate_new_incidents(random.randint(1, 5))
    st.session_state.incidents = pd.concat([st.session_state.incidents, new_incidents], ignore_index=True)

# --------- UI Header ---------
st.title("🧠 Incident Copilot - Real-time Monitoring")

# --------- Sidebar Controls ---------
st.sidebar.header("🔧 Controls")

# Queue Filter (Multi-select)
selected_queues = st.sidebar.multiselect("Select Queues", options=queues, default=queues)

# Copilot Style Dropdown Q&A
st.sidebar.markdown("### 🤖 Ask Copilot")
copilot_question = st.sidebar.selectbox("Choose a question", [
    "How many open incidents?",
    "Which queue has the most issues?",
    "List all resolved incidents",
    "Show issues for MQ1",
    "Total incidents by queue"
])

# CSV Download
st.sidebar.download_button(
    label="📥 Download CSV",
    data=st.session_state.incidents.to_csv(index=False),
    file_name="incidents.csv",
    mime="text/csv"
)

# Manual Refresh Button
if st.sidebar.button("🔁 Refresh Incidents"):
    refresh_incidents()

# --------- Auto Refresh Every 10s ---------
if time.time() - st.session_state.last_refresh > 10:
    refresh_incidents()
    st.session_state.last_refresh = time.time()

# --------- Filter Data ---------
filtered_df = st.session_state.incidents[st.session_state.incidents["Queue"].isin(selected_queues)]

# --------- Copilot Q&A Output ---------
st.subheader("🤖 Copilot Insights")

if copilot_question == "How many open incidents?":
    count = filtered_df[filtered_df["Status"] == "Open"].shape[0]
    st.info(f"There are **{count} open incidents**.")
elif copilot_question == "Which queue has the most issues?":
    top_queue = filtered_df["Queue"].value_counts().idxmax()
    st.info(f"The queue with the most issues is **{top_queue}**.")
elif copilot_question == "List all resolved incidents":
    st.write(filtered_df[filtered_df["Status"] == "Resolved"])
elif copilot_question == "Show issues for MQ1":
    st.write(filtered_df[filtered_df["Queue"] == "MQ1"])
elif copilot_question == "Total incidents by queue":
    count_df = filtered_df["Queue"].value_counts().reset_index()
    count_df.columns = ["Queue", "Count"]
    st.write(count_df)

# --------- Chart ---------
st.subheader("📊 Incident Count by Queue and Issue")
if not filtered_df.empty:
    chart_df = filtered_df.groupby(['Queue', 'Issue']).size().reset_index(name='Count')
    fig = px.bar(chart_df, x='Queue', y='Count', color='Issue', barmode='group')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No incidents found for selected queue(s).")

# --------- Incident Table ---------
st.subheader("📋 Incident Table")
st.dataframe(filtered_df.sort_values("Timestamp", ascending=False), use_container_width=True)

# --------- Auto-refresh Note ---------
st.caption("⏱️ This dashboard auto-refreshes every 10 seconds with new incidents.")
