#!/usr/bin/env python
# coding: utf-8

# # Week 1 Data Analysis and  Performance Benchmark

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


marks = np.array([[34,60,90],
 [26,66,44],
 [44,50,60],
    [55, 60, 58]
])

## Shape of the array
marks.shape
## Student Averages
marks.mean(axis=1)
## Printing Subject Averages
print("Subject averages:", marks.mean(axis=0))

##Broadcasting
grace_marks = marks + 5 
weights = np.array([0.3, 0.3, 0.4])


# Pandas Loading data and removing duplicates
df = pd.read_csv("../data/employees.csv")
## df.info()
df.describe()
df.iloc[0]                       
df.loc[0:2, ["name", "salary"]]
df[df["department"] == "IT"]      

df = df.drop_duplicates()
df["salary"] = df["salary"].fillna(df["salary"].median()).astype(int)

## Using GroupBy & Merge
summary = df.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max")
).reset_index()

c = summary.set_index("department")["headcount"]
print(f"Headcount: Sales {c['Sales']} | HR {c['HR']} | IT {c['IT']} | Finance {c['Finance']}")

depts = pd.read_csv("../data/departments.csv")
inner_m = pd.merge(df, depts, on="department", how="inner")
left_m = pd.merge(df, depts, on="department", how="left")
outer_m = pd.merge(df, depts, on="department", how="outer")

empty_dept = outer_m[outer_m["id"].isna()]["department"].values[0]
print("Outer join: department with no employees listed ->", empty_dept)

## Four Simple Charts
# Bar Chart: Average Salary by Department
plt.bar(summary["department"], summary["avg_salary"], label="Avg Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.legend()
plt.savefig("../reports/bar.png")
plt.clf()

## Histogram: Salary Distribution
plt.hist(df["salary"], bins=4, color="coral", edgecolor="black", label="Employee Count")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Count")
plt.legend()
plt.savefig("../reports/hist.png")
plt.clf()

## Scatter Plot: Employee ID vs Salary
plt.scatter(df["id"], df["salary"], color="green", label="Employees")
plt.title("Id vs Salary")
plt.xlabel(" (Years)")
plt.ylabel("Salary")
plt.legend()
plt.savefig("../reports/scatter.png")
plt.clf()

## Line Chart: Maximum Salary by Department
plt.plot(summary["department"], summary["max_salary"], marker="o", color="purple", label="Max Salary")
plt.title("Max Salary by Department")
plt.xlabel("Department")
plt.ylabel("Max Salary")
plt.legend()
plt.savefig("../reports/line.png")
plt.clf()


# In[2]:


get_ipython().run_line_magic('timeit', 'df.groupby("department")["salary"].mean()')


# ## Chart Analysis:
# 
# • Bar Chart (bar.png): The IT department has the highest average salary among all teams, while HR has the lowest.
# • Histogram (hist.png): Most employees earn within the middle salary range after filling missing entries with the median.
# • Scatter Plot (scatter.png): Employee salaries vary across different IDs, with higher-earning outliers concentrated in the IT group.
# • Line Chart (line.png): Maximum compensation peaks in the IT department and dips lowest in HR.
# 
