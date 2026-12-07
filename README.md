
# Week 1 Assessment - Data Analysis

## Setup Steps
1. Create a virtual environment: ``python -m venv .venv``
2. Activate in PowerShell: ``.venv\Scripts\Activate.ps1``
3. Install dependencies: ``pip install -r requirements.txt``
4. Run the analysis script: ``python src\task3.py``

## Summary of Findings
- IT has the highest headcount (3) and highest average salary among all departments.
- Data cleaning removed 1 duplicate entry and imputed 2 missing salaries using the median.
- An outer join with departments.csv revealed that the Legal department has 0 employees.
- Employee compensation trends upward alongside employee IDs, peaking in the IT team.
- NumPy vectorized broadcasting and dot products calculated weighted student scores efficiently.

