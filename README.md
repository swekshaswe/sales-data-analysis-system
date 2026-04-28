# 📊 Sales Data Analysis and Decision Support System

A final year B.Tech CSE project combining **Data Analytics**, **Agentic AI (Query System)**, and **DevOps (CI/CD with GitHub Actions)**.

---

## 🗂️ Project Structure

```
sales-decision-support/
│
├── data/
│   └── sales_data.csv          # Sample sales dataset (80 records)
│
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI/CD pipeline
│
├── tests/
│   └── test_analysis.py        # Automated tests (run in CI)
│
├── analysis.py                 # Data cleaning + analysis (Pandas)
├── agent.py                    # Query-based AI agent (keyword matching)
├── app.py                      # Streamlit dashboard
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| Data Analysis | Pandas |
| Dashboard | Streamlit |
| Charts | Plotly |
| AI Agent | Rule-based keyword query system |
| CI/CD | GitHub Actions |

---

## 🚀 How to Run Locally

### Step 1 — Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/sales-decision-support.git
cd sales-decision-support
```

### Step 2 — Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the Streamlit app
```bash
streamlit run app.py
```

The app will open at **http://localhost:8501** in your browser.

---

## 🧪 Run Tests Manually
```bash
python tests/test_analysis.py
```

---

## 🤖 Sample Queries for the Agent

Type any of these in the dashboard's query box:

- `Total revenue`
- `Best selling product`
- `Monthly trend`
- `Top 3 products`
- `Revenue by region`
- `Revenue by category`
- `Total orders`
- `Lowest selling product`
- `Average order value`

---

## 🔄 CI/CD with GitHub Actions

Every time you push code to the `main` branch:

1. GitHub Actions automatically runs
2. Sets up Python 3.11
3. Installs all dependencies
4. Runs `tests/test_analysis.py`
5. If tests pass → simulates deployment

You can see the pipeline status under the **Actions** tab of your GitHub repo.

---

## 📚 Project Modules Explained (for Viva)

**`analysis.py`** — Loads CSV, cleans data with Pandas (removes duplicates, null values, parses dates), and computes KPIs like total revenue, best product, monthly trends.

**`agent.py`** — Simulates an AI agent. Takes a natural language question, matches keywords, and returns a relevant answer from the data. This is the "Agentic AI" component.

**`app.py`** — Streamlit frontend. Shows KPI cards, 4 interactive Plotly charts, raw data table, and the query agent interface.

**`tests/test_analysis.py`** — Automated unit tests that verify the analysis functions work correctly. These run in the GitHub Actions pipeline.

**`.github/workflows/ci.yml`** — The DevOps component. Defines a two-job CI/CD pipeline: test job and deploy job.

---

## 👤 Author

B.Tech CSE Final Year Project  
Built with Python · Pandas · Streamlit · Plotly · GitHub Actions
