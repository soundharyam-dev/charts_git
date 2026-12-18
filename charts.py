import matplotlib.pyplot as plt
# Sample data
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 120, 200]
# 1. Line Chart
plt.plot(months, sales, label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()
plt.show()
# 2. Bar Chart
plt.bar(months, sales,label="sales")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()
plt.show()
# 3. Histogram
marks = [45, 50, 60, 65, 70, 75, 80, 85, 90]
plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
# 4. Scatter Plot
hours = [1, 2, 3, 4, 5]
scores = [40, 50, 60, 70, 90]
plt.scatter(hours, scores)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
