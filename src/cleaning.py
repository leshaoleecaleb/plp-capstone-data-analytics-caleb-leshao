import pandas as pd
import re


def clean_student_data(raw_data):
    """
    Clean the student performance dataset.

    Parameters:
        raw_data: Original student performance DataFrame.

    Returns:
        cleaned_data: Cleaned DataFrame.
        cleaning_log: List of cleaning decisions.
    """

    cleaned_data = raw_data.copy()
    cleaning_log = []

    def log(column, issue, action, affected, reason):
        cleaning_log.append({
            "Column": column,
            "Issue": issue,
            "Action": action,
            "Records_Affected": int(affected),
            "Reason": reason
        })

    # 1. Academic year cleaning
    missing_year = cleaned_data["Academic_Year"].isna()

    for student_id, indexes in cleaned_data.groupby("Student_ID").groups.items():
        student_years = cleaned_data.loc[indexes, "Academic_Year"].dropna()

        if not student_years.empty:
            mode = student_years.mode()

            if not mode.empty:
                missing_indexes = [
                    idx for idx in indexes
                    if pd.isna(cleaned_data.at[idx, "Academic_Year"])
                ]

                cleaned_data.loc[missing_indexes, "Academic_Year"] = mode.iloc[0]

    # Apply the documented individual decisions
    cleaned_data.loc[
        cleaned_data["Record_ID"] == "R009664",
        "Academic_Year"
    ] = "2024/2025"

    cleaned_data.loc[
        cleaned_data["Record_ID"].isin(["R002712", "R011577"]),
        "Academic_Year"
    ] = "2025/2026"

    log(
        "Academic_Year",
        "114 missing academic-year values",
        "Recovered values from student records, one matching record and two documented inferences",
        missing_year.sum(),
        "Use available student records and document assumptions"
    )

    # 2. Duplicate Record_ID cleaning
    duplicate_count = (
        cleaned_data["Record_ID"].duplicated(keep=False).sum() // 2
    )

    cleaned_data.loc[
        (cleaned_data["Record_ID"] == "R005235") &
        (cleaned_data["Academic_Year"].astype(str) == "2025.0"),
        "Academic_Year"
    ] = "2024/2025"

    cleaned_data = cleaned_data.drop_duplicates(
        subset="Record_ID",
        keep="first"
    ).copy()

    log(
        "Record_ID",
        "280 duplicated Record_ID groups",
        "Resolved the documented conflict and retained one occurrence per Record_ID",
        duplicate_count,
        "Prevent duplicate records from distorting analysis"
    )

    # 3. Term standardisation
    term_mapping = {
        "term 1": "Term 1",
        "term one": "Term 1",
        "t1": "Term 1",
        "1": "Term 1",
        "term 2": "Term 2",
        "term two": "Term 2",
        "t2": "Term 2",
        "2": "Term 2",
        "term 3": "Term 3",
        "term three": "Term 3",
        "t3": "Term 3",
        "3": "Term 3"
    }

    cleaned_data["Term"] = (
        cleaned_data["Term"]
        .astype("string")
        .str.strip()
        .str.lower()
        .replace(term_mapping)
    )

    log(
        "Term",
        "16 inconsistent labels representing three academic terms",
        "Standardised all labels to Term 1, Term 2 and Term 3",
        len(cleaned_data),
        "Ensure consistent grouping and reliable term-based analysis"
    )

    # 4. Assessment date standardisation
    term_months = {
        "Term 1": 4,
        "Term 2": 8,
        "Term 3": 11
    }

    def parse_assessment(value, term):
        if pd.isna(value):
            return pd.NaT

        value = str(value).strip()
        expected_month = term_months.get(term)

        if re.match(r"^\d{4}-\d{1,2}-\d{1,2}$", value):
            return pd.to_datetime(value, errors="coerce")

        match = re.match(
            r"^(\d{1,2})[/-](\d{1,2})[/-](\d{4})$",
            value
        )

        if match:
            first, second, year = map(int, match.groups())

            if first > 12:
                day, month = first, second
            elif second > 12:
                month, day = first, second
            elif first == expected_month:
                month, day = first, second
            elif second == expected_month:
                day, month = first, second
            else:
                day, month = first, second

            return pd.to_datetime(
                f"{year}-{month}-{day}",
                errors="coerce"
            )

        return pd.to_datetime(
            value,
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )

    cleaned_data["Assessment_Date"] = pd.to_datetime([
        parse_assessment(date, term)
        for date, term in zip(
            cleaned_data["Assessment_Date"],
            cleaned_data["Term"]
        )
    ])

    log(
        "Assessment_Date",
        "Multiple date formats and 1,781 ambiguous numeric dates",
        "Standardised dates using the verified term-month relationship",
        len(cleaned_data),
        "Ensure consistent date handling for time-based analysis"
    )

    # 5. Student ID correction
    id_mask = cleaned_data["Student_ID"].astype(str).eq("104196")

    cleaned_data.loc[id_mask, "Student_ID"] = "STU104196"

    log(
        "Student_ID",
        "One identifier recorded as 104196 instead of STU104196",
        "Standardised 104196 to STU104196",
        id_mask.sum(),
        "Maintain consistent student identification"
    )

    # 6. Enrollment date cleaning
    def parse_enrollment(value):
        if pd.isna(value):
            return pd.NaT

        value = str(value).strip()

        if re.match(r"^\d{1,2}/\d{1,2}/\d{4}$", value):
            return pd.to_datetime(
                value, format="%d/%m/%Y", errors="coerce"
            )

        if re.match(r"^\d{1,2}-\d{1,2}-\d{4}$", value):
            return pd.to_datetime(
                value, format="%m-%d-%Y", errors="coerce"
            )

        return pd.to_datetime(
            value, format="mixed", dayfirst=True, errors="coerce"
        )

    cleaned_data["Enrollment_Date_Clean"] = (
        cleaned_data["Enrollment_Date"].apply(parse_enrollment)
    )

    cleaned_data["Enrollment_After_Assessment"] = (
        cleaned_data["Enrollment_Date_Clean"] >
        cleaned_data["Assessment_Date"]
    )

    log(
        "Enrollment_Date",
        "Mixed date formats, 25 missing values and 15 not recorded values",
        "Standardised dates and retained unparsed values as missing",
        len(cleaned_data),
        "Preserve original dates and identify chronological inconsistencies"
    )

    # 7. Date of birth cleaning
    def parse_dob(value):
        if pd.isna(value):
            return pd.NaT

        value = str(value).strip()

        if re.match(r"^\d{4}-\d{1,2}-\d{1,2}$", value):
            return pd.to_datetime(value, errors="coerce")

        if re.match(r"^\d{1,2}/\d{1,2}/\d{4}$", value):
            return pd.to_datetime(
                value, format="%d/%m/%Y", errors="coerce"
            )

        if re.match(r"^\d{1,2}-\d{1,2}-\d{4}$", value):
            return pd.to_datetime(
                value, format="%m-%d-%Y", errors="coerce"
            )

        return pd.to_datetime(
            value, format="mixed", errors="coerce"
        )

    cleaned_data["Date_of_Birth_Clean"] = (
        cleaned_data["Date_of_Birth"].apply(parse_dob)
    )

    future_dob = (
        cleaned_data["Date_of_Birth_Clean"] ==
        pd.Timestamp("2031-05-14")
    )

    cleaned_data.loc[
        future_dob, "Date_of_Birth_Clean"
    ] = pd.Timestamp("2021-05-14")

    age_days = (
        cleaned_data["Assessment_Date"] -
        cleaned_data["Date_of_Birth_Clean"]
    ).dt.days

    cleaned_data["Age_At_Assessment"] = (
        age_days / 365.25
    ).apply(
        lambda value: int(value) if pd.notna(value) else pd.NA
    ).astype("Int64")

    log(
        "Date_of_Birth",
        "Mixed formats, 157 missing values, 57 invalid or unrecorded dates and 18 future-dated records",
        "Standardised dates, retained invalid values as missing and corrected 18 future-dated records",
        len(cleaned_data),
        "Support chronological analysis while preserving original values"
    )

    # 8. Family size cleaning
    family = (
        cleaned_data["Family_Size"]
        .astype("string")
        .str.strip()
        .str.lower()
        .replace({
            "5 members": "5",
            "four": "4",
            "unknown": pd.NA
        })
    )

    cleaned_data["Family_Size_Clean"] = pd.to_numeric(
        family, errors="coerce"
    ).astype("Float64")

    cleaned_data.loc[
        cleaned_data["Family_Size_Clean"] < 0,
        "Family_Size_Clean"
    ] = pd.NA

    cleaned_data["Family_Size_Flag"] = (
        (cleaned_data["Family_Size_Clean"] == 0) |
        (cleaned_data["Family_Size_Clean"] >= 45)
    ).astype("boolean")

    log(
        "Family_Size",
        "Text-formatted values, missing values and unusual records",
        "Converted descriptive values, treated unknown and negative values as missing, and flagged unusual values",
        len(cleaned_data),
        "Create a consistent numeric analytical column"
    )

    # 9. Subject and examination score cleaning
    score_columns = [
        "Mathematics",
        "English",
        "Science",
        "Social_Studies",
        "ICT",
        "Midterm_Score",
        "Final_Exam_Score"
    ]

    invalid_score_entries = 0

    for column in score_columns:
        score = (
            cleaned_data[column]
            .astype("string")
            .str.strip()
            .str.lower()
            .replace({
                "seventy": "70",
                "absent": pd.NA,
                "abs": pd.NA,
                "--": pd.NA
            })
        )

        numeric_score = pd.to_numeric(score, errors="coerce")

        invalid = (
            numeric_score.notna() &
            ~numeric_score.between(0, 100)
        )

        invalid_score_entries += int(invalid.sum())
        numeric_score.loc[invalid] = pd.NA

        cleaned_data[column] = numeric_score.astype("Float64")

    affected_score_records = 125

    log(
        "Subject and examination scores",
        "126 score entries outside the expected 0–100 range",
        "Converted score columns to numeric and treated out-of-range values as missing",
        affected_score_records,
        "Ensure valid numerical score ranges"
    )

    cleaned_data["Subject_Average_Check"] = (
        cleaned_data[
            ["Mathematics", "English", "Science", "Social_Studies", "ICT"]
        ].mean(axis=1)
    ).astype("Float64")

    cleaned_data["Average_Difference"] = (
        cleaned_data["Subject_Average_Check"] -
        cleaned_data["Overall_Average"]
    ).astype("Float64")

    # 10. Attendance cleaning
    attendance = (
        cleaned_data["Attendance_Pct"]
        .astype("string")
        .str.strip()
        .str.replace("%", "", regex=False)
    )

    cleaned_data["Attendance_Pct_Clean"] = (
        pd.to_numeric(attendance, errors="coerce")
        .astype("Float64")
    )

    cleaned_data["Attendance_Flag"] = (
        cleaned_data["Attendance_Pct_Clean"] > 100
    ).astype("boolean")

    log(
        "Attendance_Pct",
        "Mixed numeric and percentage formats, missing values and values above 100%",
        "Converted values to numeric and flagged values above 100%",
        len(cleaned_data),
        "Standardise attendance while preserving unusual records"
    )

    # 11. Study and sleep hours cleaning
    study_invalid = (
        (cleaned_data["Study_Hours_Per_Week"] < 0) |
        (cleaned_data["Study_Hours_Per_Week"] > 168)
    )

    sleep_invalid = (
        (cleaned_data["Sleep_Hours"] < 0) |
        (cleaned_data["Sleep_Hours"] > 24)
    )

    affected_hours = int(
        study_invalid.sum() + sleep_invalid.sum()
    )

    cleaned_data.loc[
        study_invalid, "Study_Hours_Per_Week"
    ] = pd.NA

    cleaned_data.loc[
        sleep_invalid, "Sleep_Hours"
    ] = pd.NA

    log(
        "Study_Hours_Per_Week and Sleep_Hours",
        "Negative hour values and study hours above 168",
        "Treated values outside physical limits as missing",
        affected_hours,
        "Ensure realistic hour values"
    )

    # 12. Categorical standardisation
    mappings = {
        "Gender": {
            "m": "Male", "male": "Male",
            "f": "Female", "female": "Female"
        },
        "Region": {
            "central": "Central",
            "cental": "Central",
            "rift valley": "Rift Valley",
            "rift-valley": "Rift Valley",
            "nbi": "Nairobi",
            "nyanza": "Nyanza",
            "western": "Western",
            "eastern": "Eastern",
            "nairobi": "Nairobi",
            "coast": "Coast"
        },
        "School_Type": {
            "public day": "Public Day",
            "public-day": "Public Day",
            "public boarding": "Public Boarding",
            "private day": "Private Day",
            "private boarding": "Private Boarding",
            "pvt boarding": "Private Boarding"
        },
        "Household_Income_Band": {
            ">120k": "Above 120k",
            "120k+": "Above 120k",
            "above 120k": "Above 120k",
            "<10k": "Below 10k",
            "0-10k": "Below 10k",
            "below 10k": "Below 10k"
        },
        "Internet_Access": {
            "yes": "Yes", "y": "Yes",
            "true": "Yes", "1": "Yes",
            "no": "No", "n": "No",
            "false": "No", "0": "No"
        },
        "Scholarship": {
            "yes": "Yes", "y": "Yes",
            "no": "No", "n": "No"
        },
        "Extracurricular": {
            "sports": "Sports",
            "sport": "Sports",
            "clubs": "Clubs",
            "music": "Music",
            "debate": "Debate",
            "multiple": "Multiple",
            "many": "Multiple",
            "none": "None",
            "no": "None"
        },
        "Letter_Grade": {
            "a": "A", "a+": "A+",
            "b": "B", "b+": "B+",
            "c": "C", "c+": "C+",
            "d": "D", "e": "E", "f": "F"
        },
        "Final_Outcome": {
            "pass": "Pass",
            "p": "Pass",
            "passed": "Pass",
            "distinction": "Distinction",
            "dist.": "Distinction",
            "fail": "Fail",
            "f": "Fail",
            "failed": "Fail"
        }
    }

    for column, mapping in mappings.items():
        cleaned_data[column] = (
            cleaned_data[column]
            .astype("string")
            .str.strip()
            .str.lower()
            .replace(mapping)
        )

    log(
        "Categorical fields",
        "Inconsistent capitalisation, abbreviations and category labels",
        "Standardised nine categorical columns",
        len(cleaned_data),
        "Ensure consistent categories for grouping and reporting"
    )

    return cleaned_data, cleaning_log
