# Student Performance Analytics
## Project Presentation – 10 Minutes

## Presentation Objective

To communicate the main findings of the Student Performance Analytics project and demonstrate how data analytics techniques were used to transform raw student records into actionable educational insights.

## Part 1: Project Story – 7 Minutes

### 1. Introduction and Problem – 1 Minute

Introduce the Student Performance Analytics project.

Explain that the project investigates student academic performance and identifies patterns that can help schools make evidence-based decisions.

### 2. Dataset and Data Cleaning – 1.5 Minutes

Explain that the original dataset contained 12,280 records and 36 columns.

Describe the major data-quality problems:
- Duplicate records.
- Missing values.
- Inconsistent categories.
- Invalid scores and dates.
- Incorrect or inconsistent identifiers.

Explain that the cleaning process produced 12,000 academic records and documented the cleaning decisions.

### 3. Analysis and Key Findings – 2 Minutes

Present the main findings:
- Average academic performance: 65.66.
- Pass rate: 95.50%.
- Distinction rate: 12.81%.
- Average attendance: 89.94%.
- Attendance had a moderate positive relationship with academic performance.
- Average performance increased across the three terms.

Mention the gender statistical test and explain that the observed difference was not statistically significant.

### 4. Dashboard Demonstration – 1.5 Minutes

Present the interactive Student Performance Analytics Dashboard.

Show the five KPI scorecards, performance trend, gender comparison, school-type comparison and regional comparison.

Demonstrate the Term and Region filters.

### 5. Recommendations and Conclusion – 1 Minute

Summarise the recommendations:
- Strengthen attendance monitoring.
- Support students who need academic assistance.
- Encourage consistent study habits.
- Investigate regional and school-level differences.

Conclude by explaining how data analytics can support educational decision-making.

## Part 2: Technical Walkthrough – 3 Minutes

### 1. Reusable Data Cleaning Function – 1 Minute

Open `src/cleaning.py`.

Demonstrate the `clean_student_data()` function.

Explain that it accepts raw student data and returns:
- A cleaned dataset.
- A cleaning log documenting the actions performed.

Show that the function was tested and produced 12,000 records with no duplicate Record_ID values.

### 2. SQLite Database and SQL Queries – 1 Minute

Show the SQLite database `student_performance.db`.

Explain the two tables:
- Students.
- Academic_Records.

Open `sql/queries.sql` and demonstrate examples of:
- JOIN.
- GROUP BY and HAVING.
- Window function using RANK().

### 3. Analysis and Reproducibility – 1 Minute

Show the analytical notebook.

Briefly demonstrate the exploratory analysis, KPI calculations and statistical test.

Explain that the project also produces dashboard data, a stakeholder Excel workbook and an executive summary.

## Closing Statement

The project demonstrates an end-to-end data analytics workflow, from raw data assessment and cleaning to analysis, database querying, statistical interpretation and stakeholder reporting.
