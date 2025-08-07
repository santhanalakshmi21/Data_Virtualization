# **🧠 Incident Copilot – Real-time Monitoring Dashboard**

A Streamlit-based real-time monitoring dashboard to simulate and track message queue (MQ) incidents with AI-style Copilot assistance, live data refresh, analytics, and visualizations.

# **🚀 What This App Does**

This Streamlit app simulates incident monitoring in a messaging environment (like MQ queues), offering a real-time view of incidents happening across multiple queues. It is especially useful for:

-  Monitoring Queue Health

 - Filtering and Investigating Incidents

-  Visualizing trends over time

 - Asking high-level questions like an AI Copilot assistant

 - Exporting incident data for further use

# **🧩 Key Features**
## *Feature	Description*

- 🔄 Auto-refresh (10s)	Automatically generates and displays new incidents every 10 seconds.
- 🧠 Copilot Assistant	Sidebar "Ask Copilot" lets you ask predefined questions about incidents, such as "How many open incidents?" or "Show issues for MQ1".
- 🎛️ Interactive Controls	Multi-select queue filters let users view incidents queue-wise.
- 📈 Data Visualizations	Bar chart to visualize incident count by queue and issue.
- 📋 Incident Table View	Cleanly formatted table with all incident details.
- 📥 CSV Export	Download filtered incident data as CSV directly from the sidebar.

# **🎯 How It’s Helpful**
## This dashboard is ideal for:

- DevOps and SRE teams looking for a quick way to simulate and visualize queue incidents.

- Demo and POC environments where actual MQ data is not available.

- Incident analysis training or testing scenarios.

- Automating dashboards for proactive monitoring simulations.

# **📦 Requirements**
## Make sure you have the following Python packages:

pip install streamlit pandas numpy plotly

# **▶️ How to Run**

streamlit run copilot_incident_bot.py

Then open your browser at: http://localhost:8501

# **📸 Preview**
The dashboard auto-refreshes every 10 seconds, populating new incident data. Visualizations and Copilot Q&A update accordingly.

# **📌 Future Enhancements (Optional Ideas)**
✅ ML-based incident prediction (recurring/severity)

✅ Chat-style Copilot interface

✅ Database integration (e.g., PostgreSQL, MongoDB)

✅ Notification system for critical incidents
