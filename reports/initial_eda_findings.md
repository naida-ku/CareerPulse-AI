# CareerPulse AI – Initial Workforce Analysis

## 1. Dataset Overview
- Dataset: IBM HR Analytics Employee Attrition & Performance
- Total records: 1,470
- Total columns: 35
- Missing values: 0
- Duplicate rows: 0
- Unique employee IDs: 1,470

## 2. Overall Attrition
- Employees who stayed: 83.88%
- Employees who left: 16.12%

## 3. Department-Level Attrition
- Sales: 20.63%
- Human Resources: 19.05%
- Research & Development: 13.84%

## 4. Job-Role-Level Attrition
- Sales Representative: 39.76%
- Laboratory Technician: 23.94%
- Human Resources: 23.08%
- Sales Executive: 17.48%
- Research Scientist: 16.10%
- Manufacturing Director: 6.90%
- Healthcare Representative: 6.87%
- Manager: 4.90%
- Research Director: 2.50%

## 5. Initial Observations
- Sales has the highest department-level attrition rate.
- Sales Representatives have the highest job-role-level attrition rate.
- Research Directors have the lowest job-role-level attrition rate.
- The dataset has an imbalanced attrition target, with fewer employees leaving than staying.

## 6. Important Limitation
This is a public IBM HR sample dataset. These findings are exploratory and should not be treated as evidence about an actual company's workforce or as causal explanations for employee attrition.

## 7. Overtime-Level Attrition

| Overtime Status | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| No | 1,054 | 110 | 10.44% |
| Yes | 416 | 127 | 30.53% |

### Observation
- Employees working overtime had a higher attrition rate (30.53%) than employees not working overtime (10.44%).
- The overtime group's attrition rate was approximately 2.92 times higher.
- This indicates an association, not proof that overtime causes employee attrition.

## 8. Job Satisfaction and Attrition

| Job Satisfaction Level | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 1 – Lowest | 289 | 66 | 22.84% |
| 2 | 280 | 46 | 16.43% |
| 3 | 442 | 73 | 16.52% |
| 4 – Highest | 459 | 52 | 11.33% |

### Observation
- Satisfaction level 1 has the highest attrition rate (22.84%).
- Satisfaction level 4 has the lowest attrition rate (11.33%).
- Lower job satisfaction is associated with higher attrition in this dataset.
- This association does not establish causation.

## 9. Distance from Home and Attrition

| Distance Group | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 1–5 | 632 | 87 | 13.77% |
| 6–10 | 394 | 57 | 14.47% |
| 11–15 | 115 | 25 | 21.74% |
| 16–20 | 125 | 23 | 18.40% |
| 21+ | 204 | 45 | 22.06% |

### Observation
- The 21+ distance group has the highest attrition rate (22.06%).
- The 1–5 distance group has the lowest attrition rate (13.77%).
- Distance from home shows a possible association with attrition, although the pattern is not strictly increasing.
- Distance values are dataset units and should not automatically be interpreted as kilometres.
- This analysis does not establish causation.

 Total_Employees  Employees_Left  Attrition_Rate_%
Tenure_Group                                                   
0-1                       215              75             34.88
2-3                       255              47             18.43
4-5                       306              40             13.07
6-10                      448              55             12.28
11+                       246              20              8.13

## 11. Age Group and Attrition

| Age Group | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 18–25 | 123 | 44 | 35.77% |
| 26–35 | 606 | 116 | 19.14% |
| 36–45 | 468 | 43 | 9.19% |
| 46–55 | 226 | 26 | 11.50% |
| 56+ | 47 | 8 | 17.02% |

### Observation
- The 18–25 age group has the highest attrition rate (35.77%).
- The 36–45 age group has the lowest attrition rate (9.19%).
- Attrition rates do not decrease consistently across all age groups.
- The 56+ group has a relatively small sample size of 47 employees.
- These findings show associations and do not establish causation.

## 12. Business Travel and Attrition

| Business Travel | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Travel Frequently | 277 | 69 | 24.91% |
| Travel Rarely | 1,043 | 156 | 14.96% |
| Non-Travel | 150 | 12 | 8.00% |

### Observation
- Employees who travel frequently have the highest attrition rate (24.91%).
- Employees who do not travel have the lowest attrition rate (8.00%).
- Frequent travellers have approximately 3.11 times the attrition rate of non-travellers.
- Business travel frequency is associated with different attrition rates in this dataset.
- This analysis does not establish causation.

## 13. Monthly Income and Attrition

| Income Group | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Low | 369 | 108 | 29.27% |
| Lower-Middle | 366 | 52 | 14.21% |
| Upper-Middle | 367 | 39 | 10.63% |
| High | 368 | 38 | 10.33% |

### Observation
- The Low income group has the highest attrition rate (29.27%).
- The High income group has the lowest attrition rate (10.33%).
- Attrition generally decreases across the income groups.
- The difference between the Low and High groups is 18.94 percentage points.
- Monthly income is associated with different attrition rates in this dataset, but this does not establish causation.

## 14. Work-Life Balance and Attrition

| Work-Life Balance Level | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 1 – Lowest | 80 | 25 | 31.25% |
| 2 | 344 | 58 | 16.86% |
| 3 | 893 | 127 | 14.22% |
| 4 – Highest | 153 | 27 | 17.65% |

### Observation
- Level 1 has the highest attrition rate (31.25%).
- Level 3 has the lowest attrition rate (14.22%).
- Level 4 does not have the lowest attrition rate, so the pattern is not strictly decreasing.
- The Level 1 group contains only 80 employees.
- Work-life balance is associated with different attrition rates in this dataset, but this does not establish causation.

## 15. Relationship Satisfaction and Attrition

| Relationship Satisfaction Level | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 1 – Lowest | 276 | 57 | 20.65% |
| 2 | 303 | 45 | 14.85% |
| 3 | 459 | 71 | 15.47% |
| 4 – Highest | 432 | 64 | 14.81% |

### Observation
- Level 1 has the highest attrition rate (20.65%).
- Level 4 has the lowest attrition rate (14.81%).
- Levels 2, 3 and 4 have relatively similar attrition rates.
- These results show associations and do not establish causation.