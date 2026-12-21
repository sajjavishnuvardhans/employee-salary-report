import pandas as pd
import matplotlib.pyplot as plt

# Load Day 3 file
df = pd.read_csv("employees.csv")

# 1. BAR CHART - Average Salary per Department
avg_salary = df.groupby("department")["salary"].mean()

plt.figure()
plt.bar(avg_salary.index, avg_salary.values, color=["skyblue", "orange", "green", "pink"])
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Values on bars
for i, v in enumerate(avg_salary.values):
    plt.text(i, v + 1000, f"{int(v)}", ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig("bar_avg_salary.png")
plt.show()

# 2. HISTOGRAM - Salaries with 5 bins
plt.figure()
plt.hist(df["salary"], bins=5, color="purple", edgecolor="black")
plt.title("Histogram of Salaries")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("histogram_salary.png")
plt.show()

# 3. SCATTER PLOT - id vs salary coloured by department
plt.figure()
for dept, group in df.groupby("department"):
    plt.scatter(group["id"], group["salary"], label=dept)

plt.title("ID vs Salary by Department")
plt.xlabel("ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.tight_layout()
plt.savefig("scatter_id_salary.png")
plt.show()

# 4. LINE CHART - Monthly Sales
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure()
plt.plot(months, sales, marker="o", linestyle="-", color="red", label="Sales")
plt.title("Monthly Sales (Jan to Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("line_monthly_sales.png")
plt.show()

print("All 4 charts saved as PNG!")