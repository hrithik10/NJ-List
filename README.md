# 🏢 New Joiner Intelligence Dashboard

> **A Streamlit analytics dashboard for understanding why employees join a consulting organization.**

Built with **Streamlit + Plotly**, this dashboard delivers four layers of analysis — Descriptive, Diagnostic, Predictive, and Prescriptive — across every dimension of the new joiner dataset.

---

## 🚀 Live Demo

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

---

## 📊 Dashboard Features

### Tab 1 — Descriptive Analysis
- **Interactive Drilldown Donut Chart** — click to switch between Department / Role / Consulting Domain
- **Location × Gender Bar Chart** — geospatial hiring breakdown
- **Education Breakdown Donut** — qualification mix at a glance
- **Experience & Age Histograms** — talent seniority profile
- **Cumulative Joining Timeline** — onboarding velocity over time
- **University Distribution** — top talent sources
- **Salary Band Sunburst** — Dept → Role → Band hierarchy

### Tab 2 — Diagnostic Deep-Dive
- **Salary vs Experience Bubble Chart** — per-department trend lines
- **Education × Experience Salary Heatmap** — compensation matrix
- **Gender Pay Gap Analysis** — equity by department
- **Education → Department → Location Sankey Flow** — talent pathway mapping
- **Department Radar Chart** — normalized profile comparison
- **Salary Spread Boxplots** — by consulting domain

### Tab 3 — Predictive Insights
- **Onboarding Velocity Projection** — linear trend extrapolation
- **Salary Risk Heatmap** — under/over-compensation flags
- **Retention Risk Scatter** — experience vs salary gap with risk labels

### Tab 4 — Prescriptive Actions
- **Action Cards** — 6 prioritized recommendations with timelines
- **Priority Matrix Chart** — impact × urgency × effort bubble plot

### Tab 5 — Raw Data & Profiles
- **Searchable table** with conditional formatting
- **Filtered CSV download** button
- **Dynamic summary statistics**

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Streamlit](https://streamlit.io) | Web app framework |
| [Plotly](https://plotly.com/python/) | Interactive charts |
| [Pandas](https://pandas.pydata.org) | Data manipulation |
| [NumPy](https://numpy.org) | Numerical analysis |
| [OpenPyXL](https://openpyxl.readthedocs.io) | Excel file reading |

---

## 📦 Local Setup

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/new-joiner-dashboard.git
cd new-joiner-dashboard

# 2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## ☁️ Deploy on Streamlit Cloud (Free)

1. **Fork** this repository to your GitHub account
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **"New App"**
4. Select your forked repo, branch `main`, and file `app.py`
5. Click **"Deploy!"**

> ✅ No server needed. Streamlit Cloud hosts it for free.

---

## 📁 File Structure

```
new-joiner-dashboard/
├── app.py                          # Main Streamlit application
├── consulting_company_new_joiners.xlsx  # Dataset
├── requirements.txt                # Python dependencies
├── .streamlit/
│   └── config.toml                 # Dark theme + server config
└── README.md                       # This file
```

---

## 🎯 Business Objective

> **"To understand why employees join the organization"**

The dashboard answers this through four analytical lenses:

| Type | Question Answered |
|------|-------------------|
| 📊 **Descriptive** | *Who* is joining, from where, with what profile? |
| 🔍 **Diagnostic** | *Why* are certain departments / profiles more represented? |
| 🔮 **Predictive** | *What* patterns will continue or change? |
| 💡 **Prescriptive** | *What* should HR and leadership do next? |

---

## 🧠 Key Insights

- **APAC dominates hiring** — Singapore, Bangalore, and Hong Kong account for the majority of joiners, reflecting the firm's regional expansion
- **Experience-Salary correlation is strong** — compensation is tightly tied to seniority, validating the firm's merit-based pay model
- **AI & Analytics talent attracts premium salaries** — but lacks a clear career ladder, creating retention risk
- **All joiners are Full-Time** — no contractor/gig workforce, suggesting a culture of long-term talent investment
- **MBA from elite schools commands entry premium** — INSEAD, Wharton, and LBS graduates enter at higher salary bands

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

*Built with ❤️ using Streamlit + Plotly*
