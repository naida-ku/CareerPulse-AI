-- ==========================================
-- CareerPulse AI
-- HR Employee Attrition Analysis
-- Database: PostgreSQL
-- Dataset: IBM HR Analytics
-- ==========================================


-- 1. Overall Employee Attrition

SELECT
    attrition,
    COUNT(*) AS total_employees,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM hr_employee_attrition),
        2
    ) AS percentage
FROM hr_employee_attrition
GROUP BY attrition
ORDER BY attrition;


-- ==========================================
-- 2. Department-wise Employee Attrition
-- ==========================================

SELECT
    department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY department
ORDER BY attrition_percentage DESC;


-- ==========================================
-- 3. Overtime-wise Employee Attrition
-- ==========================================

SELECT
    overtime,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY overtime
ORDER BY attrition_percentage DESC;


-- ==========================================
-- 4. Job Satisfaction-wise Employee Attrition
-- ==========================================

SELECT
    job_satisfaction,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY job_satisfaction
ORDER BY job_satisfaction;


-- ==========================================
-- 5. Age Group-wise Employee Attrition
-- ==========================================

SELECT
    CASE
        WHEN age < 25 THEN 'Below 25'
        WHEN age BETWEEN 25 AND 34 THEN '25-34'
        WHEN age BETWEEN 35 AND 44 THEN '35-44'
        WHEN age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55 and Above'
    END AS age_group,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY age_group
ORDER BY MIN(age);


-- ==========================================
-- 6. Years at Company-wise Employee Attrition
-- ==========================================

SELECT
    CASE
        WHEN years_at_company BETWEEN 0 AND 2 THEN '0-2 Years'
        WHEN years_at_company BETWEEN 3 AND 5 THEN '3-5 Years'
        WHEN years_at_company BETWEEN 6 AND 10 THEN '6-10 Years'
        ELSE 'Above 10 Years'
    END AS experience_group,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY experience_group
ORDER BY MIN(years_at_company);


-- ==========================================
-- 7. Salary-wise Employee Attrition
-- ==========================================

SELECT
    CASE
        WHEN monthly_income < 3000 THEN 'Below 3000'
        WHEN monthly_income BETWEEN 3000 AND 5999 THEN '3000-5999'
        WHEN monthly_income BETWEEN 6000 AND 9999 THEN '6000-9999'
        ELSE '10000 and Above'
    END AS salary_group,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY salary_group
ORDER BY MIN(monthly_income);


-- ==========================================
-- 8. Business Travel-wise Employee Attrition
-- ==========================================

SELECT
    business_travel,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY business_travel
ORDER BY attrition_percentage DESC;


-- ==========================================
-- 9. Gender-wise Employee Attrition
-- ==========================================

SELECT
    gender,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY gender
ORDER BY attrition_percentage DESC;


-- ==========================================
-- 10. Job Role-wise Employee Attrition
-- ==========================================

SELECT
    job_role,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY job_role
ORDER BY attrition_percentage DESC;


-- ==========================================
-- 11. Marital Status-wise Employee Attrition
-- ==========================================

SELECT
    marital_status,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2
    ) AS attrition_percentage
FROM hr_employee_attrition
GROUP BY marital_status
ORDER BY attrition_percentage DESC;