
-- QUERY 1: Average academic performance by school type
SELECT
    s.School_Type,
    COUNT(DISTINCT a.Student_ID) AS Number_of_Students,
    ROUND(AVG(a.Overall_Average), 2) AS Average_Performance
FROM Academic_Records a
JOIN Students s
    ON a.Student_ID = s.Student_ID
GROUP BY s.School_Type
ORDER BY Average_Performance DESC;


-- QUERY 2: Student performance by region
SELECT
    s.Region,
    COUNT(DISTINCT a.Student_ID) AS Number_of_Students,
    ROUND(AVG(a.Overall_Average), 2) AS Average_Performance
FROM Academic_Records a
JOIN Students s
    ON a.Student_ID = s.Student_ID
GROUP BY s.Region
ORDER BY Average_Performance DESC;


-- QUERY 3: Identify terms with at least 1000 records
SELECT
    Term,
    COUNT(*) AS Total_Records,
    ROUND(AVG(Overall_Average), 2) AS Average_Performance
FROM Academic_Records
GROUP BY Term
HAVING COUNT(*) >= 1000
ORDER BY Average_Performance DESC;


-- QUERY 4: Student average performance ranking
SELECT
    Student_ID,
    Term,
    ROUND(Overall_Average, 2) AS Overall_Average,
    RANK() OVER (
        PARTITION BY Term
        ORDER BY Overall_Average DESC
    ) AS Performance_Rank
FROM Academic_Records
WHERE Overall_Average IS NOT NULL;


-- QUERY 5: Average performance by final outcome
SELECT
    Final_Outcome,
    COUNT(*) AS Total_Records,
    ROUND(AVG(Overall_Average), 2) AS Average_Performance
FROM Academic_Records
GROUP BY Final_Outcome
ORDER BY Average_Performance DESC;
