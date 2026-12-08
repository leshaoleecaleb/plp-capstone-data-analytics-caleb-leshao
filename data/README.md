# Dataset Documentation

## 1. Dataset Name

Student Performance Analytics Dataset

## 2. Dataset Source

This project uses a synthetic student performance dataset created for educational and analytical purposes.

The dataset is not collected from actual schools or individual students. It is not a Kaggle dataset or an official government education dataset.

## 3. Dataset Description

The original dataset contained:

- 12,280 records
- 36 columns

After cleaning and validation, the analytical dataset contains:

- 12,000 academic records
- 46 columns
- 4,059 unique student IDs

The dataset includes information about academic performance, attendance, study habits, school characteristics, assessment periods and selected demographic attributes.

## 4. Data Quality and Cleaning

The dataset was checked for:

- Missing values
- Duplicate records
- Inconsistent formats
- Invalid numerical values
- Inconsistent categorical labels
- Date inconsistencies

Cleaning decisions were documented in the cleaning notebook and reusable Python cleaning function.

The cleaned dataset is stored in:

`data/student_performance_combined.csv`

## 5. Ethics and Privacy

Although the dataset is synthetic, it contains fields that resemble personal or potentially sensitive student information.

Examples include:

- Student IDs
- Date of birth
- Gender
- Region
- Household and family characteristics
- Parent or guardian-related information, where present

These fields were treated carefully during analysis.

Student IDs are pseudonymous identifiers rather than real names. They were retained where necessary to connect academic records and identify duplicate records.

No real student names, contact details, addresses or other direct identifiers are intentionally published as part of this project.

The dataset is synthetic, so it does not represent identifiable real students. However, the presence of demographic and household-like fields means the data should still be handled responsibly.

## 6. Published Data and Privacy Protection

The published project is intended for educational demonstration.

- No real student identities are represented.
- Student identifiers are pseudonymous.
- Analysis focuses on aggregated academic performance and group-level patterns.
- Dashboard outputs present summary indicators and comparisons rather than individual student profiles.
- No attempt should be made to identify individuals from the published outputs.

## 7. Licence and Usage

No external dataset licence applies because the dataset is synthetic and used for this educational project.

The dataset and analysis are provided for learning, demonstration and portfolio purposes. They should not be treated as evidence of actual school performance.

## 8. Date Accessed

The dataset was available to the project during the capstone development period in December 2026.

## 9. Responsible Use

The findings should not be used to make real decisions about students or schools without validation using appropriate real-world data, ethical approval where required, and proper privacy safeguards.
