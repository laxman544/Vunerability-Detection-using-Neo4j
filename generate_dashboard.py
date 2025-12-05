import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots

df = pd.read_csv("../data/vuln_training.csv")

fig1 = px.bar(df, x="severity", title="Severity Count")
fig2 = px.pie(df, names="severity", title="Severity Distribution")

master_fig = make_subplots(rows=1, cols=2, subplot_titles=("Bar Chart", "Pie Chart"))

for trace in fig1.data:
    master_fig.add_trace(trace, row=1, col=1)

for trace in fig2.data:
    master_fig.add_trace(trace, row=1, col=2)

master_fig.update_layout(height=500, width=900)
master_fig.write_html("../dashboard.html")

print("Dashboard created: dashboard.html")
