# Remote vs Onsite Analysis

A professional, multi-page interactive data analytics dashboard built with **Streamlit** and **Plotly**, analyzing workforce productivity across **Onsite**, **Remote**, and **Hybrid** work arrangements.

---

## Overview

This dashboard provides data-driven insights into how work mode affects employee efficiency, task completion, and overall productivity. It is designed for HR analysts, team leads, and organizational decision-makers who want to make evidence-backed workforce strategy decisions.

---

## Features

- **Dark / Light Mode** toggle for accessibility
- **6 fully interactive pages** with dynamic filtering
- **Sidebar filters** by Department, Work Mode, Location, Gender, and Age Group
- **Plotly charts** — Bar, Line, Area, Violin, Box, Scatter, Pie, Radar
- **KPI cards** with key performance metrics
- **Trend analysis** with month-over-month performance tracking
- **Comparative analysis** with statistical summaries
- **Actionable recommendations** on the Conclusion page

---

## Pages

| Page | Description |
|---|---|
| **Overview** | Executive summary — KPIs, work mode comparison, scatter trends |
| **Descriptive Analysis** | Statistical breakdown by department and work mode |
| **Trend Analysis** | Month-over-month efficiency and utilization trends |
| **Comparative Analysis** | Side-by-side work mode performance with box and violin plots |
| **KPI Dashboard** | Employee-level ranking, top performers, at-risk employees, quadrant map |
| **Conclusion** | Final findings, key takeaways, and strategic recommendations |

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core language |
| Streamlit | Web application framework |
| Plotly | Interactive visualizations |
| Pandas | Data manipulation |
| NumPy | Numerical operations |

---

## Project Structure

```
Remote-vs-Onsite-Analysis/
│
├── app.py                        # Main Streamlit application
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore rules
│
└── data/
    ├── cleaned_data.csv          # Primary task-level dataset
    └── final_productivity_data.csv  # Employee productivity metrics
```

---

## Dataset Columns

### `cleaned_data.csv`
| Column | Description |
|---|---|
| `task_id` | Unique task identifier |
| `employee_id` | Unique employee identifier |
| `work_mode` | Onsite / Remote / Hybrid |
| `efficiency` | Task efficiency score |
| `utilization_rate` | Employee utilization (0–1) |
| `actual_hours` | Hours actually spent |
| `estimated_hours` | Initially estimated hours |
| `completion_time` | Time taken to complete task |
| `department` | Employee department |
| `location` | City/region |
| `gender` | Employee gender |
| `age` | Employee age |
| `job_role` | Role title |

### `final_productivity_data.csv`
| Column | Description |
|---|---|
| `employee_id` | Unique employee identifier |
| `tasks_completed` | Total tasks completed |
| `avg_task_time` | Average time per task |
| `efficiency` | Overall efficiency score |

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/joshikushagra/Remote-vs-Onsite-Analysis.git
cd Remote-vs-Onsite-Analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

The app will open at **http://localhost:8501**

---

## Screenshots

> Dashboard includes a dark/light mode toggle, sidebar navigation, interactive filters, and 6 analytical pages.

---

## Key Insights

- Work mode has a **statistically measurable impact** on efficiency and utilization
- **Hybrid workers** tend to score highest across combined KPIs
- Department-level variance highlights **structural performance gaps**
- A consistent share of employees fall below median on both efficiency and utilization — flagged as **at-risk**

---

## Author

**Kushagra Joshi**  
[github.com/joshikushagra](https://github.com/joshikushagra)

---

## License

This project is for academic and analytical purposes.
