
# Student Performance Analytics Capstone

## 1. Project Overview

This project analyses student academic performance to identify patterns associated with learning outcomes and provide evidence that school administrators can use to support better academic performance.

The project uses a synthetic school performance dataset containing 12,280 original records and 36 columns. After data cleaning and validation, the analytical dataset contains 12,000 academic records.

## 2. Stakeholder and Business Problem

**Primary stakeholder:** School administrators and academic performance coordinators.

**Decision context:** School administrators need to understand which academic and attendance patterns are associated with student performance so they can decide where to focus academic support, monitor performance across school terms, and identify areas that may need further investigation.

**Main business question:**

What patterns and factors are associated with student academic performance, and how can schools use these insights to support better learning outcomes?

## 3. Project Objectives

- Audit the dataset across key data-quality dimensions.
- Clean and validate inconsistent, missing, duplicated and invalid records.
- Document cleaning decisions and create a reusable Python cleaning function.
- Store and analyse data using SQLite and SQL.
- Perform exploratory data analysis and student performance segmentation.
- Calculate key performance indicators.
- Apply statistical testing to examine differences in academic performance.
- Build an interactive dashboard.
- Communicate findings and recommendations to stakeholders.

## 4. Success Criteria

The project aims to:

- Produce a cleaned dataset with no duplicate academic record IDs.
- Document data-quality issues and cleaning decisions.
- Calculate clearly defined academic performance KPIs.
- Identify performance patterns across terms, gender, school types and regions.
- Use statistical testing to assess whether observed group differences are statistically significant.
- Provide an accessible dashboard and stakeholder-friendly reports.

## 5. Tools and Technologies

- Python
- pandas and NumPy
- Matplotlib and Seaborn
- SQLite and SQL
- SciPy
- Jupyter Notebook / Google Colab
- Looker Studio
- Excel
- Git and GitHub

## 6. Dataset and Cleaning

The dataset is synthetic and was used for educational and analytical purposes. It does not represent actual identifiable students or schools.

| Description | Result |
|---|---:|
| Original records | 12,280 |
| Original columns | 36 |
| Cleaned academic records | 12,000 |
| Cleaned columns | 46 |
| Unique students after cleaning | 4,059 |
| Duplicate record IDs after cleaning | 0 |

The cleaning process addressed duplicate records, missing values, inconsistent formats, invalid values, date inconsistencies and categorical standardisation.

The original data was retained separately from the cleaned analytical data.

## 7. Key Findings

| Indicator | Result |
|---|---:|
| Average academic performance | 65.66 |
| Pass rate | 95.50% |
| Distinction rate | 12.81% |
| Average attendance | 89.94% |
| Average weekly study hours | 9.85 |

Additional findings:

- Attendance had a moderate positive correlation with academic performance (r = 0.475).
- Weekly study hours had a weak positive correlation with academic performance (r = 0.251).
- Sleep hours had a negligible correlation with academic performance (r = -0.013).
- Average performance increased across the three terms.
- The difference in average performance between female and male students was not statistically significant (p = 0.358).

These findings describe associations in the synthetic dataset and should not be interpreted as proof of causation.

## 8. Recommendations

1. **Monitor attendance:** Investigate attendance patterns and consider support for students with lower attendance, since attendance showed a moderate positive association with performance.
2. **Track performance by term:** Review term-level results to identify students or groups whose performance declines.
3. **Use targeted academic support:** Investigate students with lower academic averages and provide appropriate learning support.
4. **Avoid unsupported gender-based interventions:** The statistical test did not identify a significant difference in average performance between female and male students.
5. **Continue monitoring:** Use regular performance reporting to assess whether interventions are associated with improved outcomes.

## 9. Interactive Dashboard

The dashboard provides five KPI scorecards:

- Average academic performance
- Pass rate
- Distinction rate
- Average attendance
- Average weekly study hours

It also includes four performance breakdowns:

- Performance by term
- Performance by gender
- Performance by school type
- Performance by region

Users can explore the results using Term and Region filters.

**[Open the Student Performance Dashboard](https://datastudio.google.com/reporting/7a0368d5-94e7-43c7-8773-09c9b755cfb3)**

## 10. Repository Structure

```text
plp-capstone-data-analytics-caleb-leshao/
│
├── data/
│   ├── README.md
│   └── student_performance_combined.csv
│
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
├── reports/
│   ├── executive_summary.md
│   ├── slides.pdf
│   ├── student_performance_stakeholder_summary.xlsx
│   ├── kpi_scorecard.csv
│   └── dashboard data files
│
├── sql/
│   └── queries.sql
│
├── src/
│   └── cleaning.py
│
├── requirements.txt
├── student_performance.db
└── README.md
```

## 11. How to Run the Project

1. Clone this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Open Google Colab or Jupyter Notebook.
4. Run the notebooks in the following order:

   - `notebooks/01_cleaning.ipynb`
   - `notebooks/02_eda.ipynb`
   - `notebooks/03_analysis.ipynb`

5. Review the SQL queries in `sql/queries.sql`.
6. Explore the reports and interactive dashboard.

## 12. Limitations

- The dataset is synthetic and may not reflect real-world school conditions.
- Correlation does not establish causation.
- Some unusual values were retained or flagged where there was insufficient evidence to justify changing them.
- Findings should be validated using real school data before making actual education policy or resource-allocation decisions.

## 13. Author

**Caleb Leshao**

GitHub: [leshaoleecaleb](https://github.com/leshaoleecaleb)
