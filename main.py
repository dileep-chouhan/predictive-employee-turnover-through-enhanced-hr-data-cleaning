import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
num_employees = 500
data = {
    'EmployeeID': range(1, num_employees + 1),
    'Age': np.random.randint(20, 60, size=num_employees),
    'Department': np.random.choice(['Sales', 'Marketing', 'Engineering', 'HR', 'Finance'], size=num_employees),
    'YearsOfExperience': np.random.randint(0, 30, size=num_employees),
    'Salary': np.random.randint(40000, 150000, size=num_employees),
    'PerformanceRating': np.random.choice(['Excellent', 'Good', 'Average', 'Below Average', 'Poor'], size=num_employees, p=[0.1, 0.25, 0.4, 0.2, 0.05]),
    'SatisfactionScore': np.random.randint(1, 11, size=num_employees), # 1-10 scale
    'LeftCompany': np.random.choice([True, False], size=num_employees, p=[0.2, 0.8]) # 20% turnover rate
}
df = pd.DataFrame(data)
#Introduce some messy data: missing values and inconsistent data types
df.loc[np.random.choice(df.index, size=50), 'Salary'] = np.nan
df.loc[np.random.choice(df.index, size=20), 'PerformanceRating'] = 'N/A'
df.loc[np.random.choice(df.index, size=10), 'Age'] = 'Unknown'
# --- 2. Data Cleaning ---
#Handle missing values
df['Salary'].fillna(df['Salary'].mean(), inplace=True) #Impute missing salaries with the mean
df['PerformanceRating'].replace('N/A', 'Average', inplace=True) #Replace 'N/A' with 'Average'
#Convert Age to numeric, coercing errors to NaN and then imputing
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
df['Age'].fillna(df['Age'].mean(), inplace=True)
# --- 3. Analysis ---
#Analyze turnover rate by department
turnover_by_department = df.groupby('Department')['LeftCompany'].mean() * 100
print("Turnover Rate by Department:\n", turnover_by_department)
#Analyze relationship between satisfaction and turnover
correlation = df['SatisfactionScore'].corr(df['LeftCompany'].astype(int))
print("\nCorrelation between Satisfaction Score and Turnover:", correlation)
# --- 4. Visualization ---
plt.figure(figsize=(10, 6))
sns.barplot(x=turnover_by_department.index, y=turnover_by_department.values)
plt.title('Employee Turnover Rate by Department')
plt.xlabel('Department')
plt.ylabel('Turnover Rate (%)')
plt.grid(True)
plt.tight_layout()
# Save the plot to a file
output_filename = 'turnover_by_department.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
plt.figure(figsize=(8,6))
sns.scatterplot(x='SatisfactionScore', y='LeftCompany', data=df)
plt.title('Satisfaction Score vs. Turnover')
plt.xlabel('Satisfaction Score')
plt.ylabel('Left Company (1=True, 0=False)')
plt.grid(True)
plt.tight_layout()
output_filename2 = 'satisfaction_vs_turnover.png'
plt.savefig(output_filename2)
print(f"Plot saved to {output_filename2}")