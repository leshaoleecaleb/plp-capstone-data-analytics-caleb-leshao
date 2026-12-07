# Student Performance Analytics

## Project Overview

Student Performance Analytics is an end-to-end educational data analytics project that investigates academic performance, attendance, study habits and student outcomes.

The project demonstrates how raw data can be assessed, cleaned, analysed and transformed into useful insights through Python, SQL, statistical analysis and interactive visualisation.

**Important:** The dataset used in this project is synthetic and was generated for educational and analytical demonstration purposes. It does not represent verified records from actual schools or students.

## Business Question

What patterns and factors are associated with student academic performance, and how can schools use these insights to support better learning outcomes?

## Project Objectives

- Assess and improve the quality of the original dataset.
- Develop a reusable data-cleaning function.
- Store structured data in an SQLite database.
- Perform exploratory data analysis.
- Analyse performance using SQL.
- Calculate key performance indicators.
- Conduct statistical testing.
- Build an interactive dashboard.
- Produce stakeholder reporting and recommendations.

## Dataset

The original dataset contains 12,280 records and 36 columns.

After cleaning, the analytical dataset contains 12,000 academic records and 4,059 unique student identifiers.

See `data/README.md` for dataset documentation.

## Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQLite and SQL
- SciPy
- Google Colab
- Google Sheets
- Looker Studio
- Microsoft Excel

## Key Findings

- Average academic performance: 65.66 points.
- Pass rate: 95.50%.
- Distinction rate: 12.81%.
- Average attendance: 89.94%.
- Average weekly study hours: 9.85.
- Attendance had a moderate positive relationship with academic performance.
- Average performance increased across the three academic terms.
- The gender performance difference was not statistically significant.

## Interactive Dashboard

[View the Student Performance Analytics Dashboard](https://datastudio.google.com/reporting/7a0368d5-94e7-43c7-8773-09c9b755cfb3)

## Project Structure

- `data/` – Original dataset and dataset documentation.
- `notebooks/` – Main analysis notebook.
- `src/` – Reusable data-cleaning function.
- `sql/` – SQL analysis queries.
- `reports/` – KPI scorecard, dashboard data, Excel summary, executive summary and presentation outline.

## Reproducibility

The project uses a documented cleaning function and SQL queries to support repeatable analysis.

The original dataset is preserved separately from the cleaned analytical data.

## Limitations

The dataset is synthetic. Findings demonstrate analytical methods and should not be interpreted as evidence about actual students or schools. Correlations indicate associations rather than causation.

## Author

Caleb Leshao

Educational Data Analytics Capstone Project
