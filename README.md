# Week 1 Assessment
## Setup Steps
1. Create a virtual environment: `python -m venv .venv`
2. Activate it: ./venv/bin/Activate.ps1 and install packages: `pip install -r requirements.txt`
3. Navigate to source folder: cd src
4. Run each script: `python Task_1.py` for Task 1
5. Run each script: `python Task_2.py` for Task 2
6. Run each script: `python Task_3.py` for Task 3
7.Navigate to notebooks/analysis.ipynb and run all for Task_4

## Summary of Findings
- IT has the highest headcount (3) and highest average salary among all departments.
- Cleaning removed 1 duplicate record and imputed 2 missing salaries using the median (₹65,000).
- An outer join with `departments.csv` revealed that the Legal department currently has 0 employees.
- Employee compensation scales linearly with years of experience across all teams.
- NumPy vectorized broadcasting and dot products processed student grades cleanly without loops.

