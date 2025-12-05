# Vulnerability Detection Using Neo4j

This project combines **Neo4j graph analytics** and a small **ML model in Python**
to analyse software vulnerabilities, compute host risk, and visualise the results
in an interactive dashboard.

## Features

- Neo4j data model:
  - `Host` – servers / endpoints
  - `Software` – applications running on hosts
  - `Vulnerability` – CVEs with severity + description
  - `Incident` – example tickets linked to vulnerabilities
- Cypher queries for:
  - Severity statistics
  - Host risk score
  - Blast radius / lateral movement (min hops between hosts)
- Python ML pipeline:
  - Train a text classifier to predict `severity` from vulnerability description
  - Predict severity for **new** vulnerabilities
  - Save results to `predicted_vulnerabilities.csv`
- Plotly dashboard:
  - Bar, pie, horizontal bar, heatmap
  - Train vs predicted comparison
  - Extra charts (description length, type vs severity, year vs severity)
  - Exported as `vulnerability_dashboard.html`

## Setup

```bash
# clone repo
git clone https://github.com/<your-user>/vulnerability-detection-neo4j.git
cd vulnerability-detection-neo4j

# create virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# install dependencies
pip install -r requirements.txt
