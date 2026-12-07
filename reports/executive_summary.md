# Executive Summary

## 1. Project Overview

This project analyses student academic performance using a combined school performance dataset.

The analysis focuses on understanding academic outcomes, attendance, study habits, gender, school type, regional differences and performance across academic terms.

The project applies data-quality assessment, data cleaning, exploratory data analysis, SQL analysis and statistical testing to produce reliable insights.

The final objective is to provide school stakeholders with evidence that can support informed decisions about student performance and academic improvement.

## 2. Big Idea and Business Problem

Schools collect large amounts of student academic and demographic information. However, without proper analysis, it can be difficult to identify performance patterns, understand factors associated with academic outcomes and recognise areas requiring improvement.

This project addresses the need to transform raw student records into meaningful information that school stakeholders can use.

The central business question is:

**What patterns and factors are associated with student academic performance, and how can schools use these insights to support better learning outcomes?**

The analysis examines:

- Academic performance across terms.
- Differences in performance by gender.
- Performance across school types and regions.
- The relationship between attendance and academic performance.
- The relationship between weekly study hours and academic performance.
- Overall pass and distinction rates.

## 3. Key Findings

### 3.1 Overall Academic Performance

- Average academic performance was 65.66 points.
- The overall pass rate was 95.50%.
- The distinction rate was 12.81%.

### 3.2 Attendance and Study Habits

- Average attendance was 89.94%.
- Average weekly study time was 9.85 hours.
- Attendance had a moderate positive relationship with academic performance (correlation = 0.475).
- Weekly study hours had a weak positive relationship with academic performance (correlation = 0.251).
- Sleep hours showed a negligible relationship with academic performance (correlation = -0.013).

### 3.3 Performance Across Terms

- Term 1: 64.78
- Term 2: 65.71
- Term 3: 66.49

### 3.4 Gender Performance

- Female students recorded an average of 65.76.
- Male students recorded an average of 65.55.
- The difference was not statistically significant (p = 0.358).

### 3.5 School Type

- Private boarding schools recorded the highest average performance at 66.56.
- Public boarding schools recorded the lowest average performance at 65.11.

### 3.6 Regional Performance

- Nyanza recorded the highest regional average at 66.68.
- Eastern recorded the lowest regional average at 65.02.

These findings describe patterns and associations in the dataset. They do not establish that any single factor causes higher or lower academic performance.

## 4. Recommendations

### 4.1 Strengthen Attendance Monitoring

Schools should monitor student attendance regularly and identify students with frequent absences. Early intervention and appropriate support may help improve academic participation.

### 4.2 Support Students with Lower Academic Performance

Schools should use assessment results to identify students who may need additional academic support, remedial lessons and individual learning assistance.

### 4.3 Encourage Consistent Study Habits

Schools should promote structured study schedules, effective revision practices and access to learning resources.

### 4.4 Investigate Regional Performance Differences

School stakeholders should investigate the reasons behind regional performance differences and identify practices that can be shared across schools.

### 4.5 Promote Equal Learning Opportunities

The small gender performance difference was not statistically significant. Schools should continue providing equal learning opportunities and support based on individual student needs.

### 4.6 Review School-Level Performance

School administrators should examine performance within individual schools rather than relying only on broad school-type averages.

## 5. Expected Impact

The project is expected to support better educational decision-making by:

- Helping school administrators monitor academic performance using measurable indicators.
- Identifying attendance patterns associated with academic outcomes.
- Supporting early identification of students who may require additional academic assistance.
- Helping stakeholders compare performance across terms, genders, school types and regions.
- Providing an interactive dashboard for monitoring key performance indicators.
- Encouraging evidence-based planning and allocation of academic support resources.

## 6. Project Limitations

1. **Data quality:** Some original records contained missing, duplicated, inconsistent and invalid values. Cleaning decisions were documented, but some information could not be recovered.
2. **Missing information:** Missing demographic and academic values may affect some comparisons and reduce the number of usable observations.
3. **Association versus causation:** Correlations do not prove that attendance or study hours directly cause changes in academic performance.
4. **Unknown assessment formula:** The original formula used to calculate Overall_Average was not provided. The original values were therefore preserved, while invalid values were excluded from the clean analytical average.
5. **Representativeness:** The findings describe the available dataset and may not represent every school or student population.
6. **Historical data:** The analysis reflects the records available in the dataset and may not describe current conditions in every school.

## 7. Conclusion

The project demonstrates how data cleaning, exploratory analysis, SQL, statistical testing and dashboard development can transform raw student records into useful educational insights.

The findings highlight attendance as an important factor associated with academic performance, show an increase in average performance across the three terms, and identify differences across school types and regions.

The interactive dashboard provides stakeholders with a practical tool for exploring these patterns and supporting evidence-based educational decisions.
