# 1. Importing Library
import matplotlib.pyplot as plt
# 2. Creating Dataset
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
temperature = [20, 25, 35, 31, 40]
sales = [150, 200, 120, 180, 300]
# 3. Line Plot
plt.figure(figsize=(6, 4))
plt.plot(months, temperature, marker='o')
plt.title("Line Plot - Monthly Temperature Analysis")
plt.xlabel("Months")
plt.ylabel("Temperature (°C)")
plt.show()
# 4. Bar Plot
plt.figure(figsize=(6, 4))
plt.bar(months, sales)
plt.title("Bar Chart - Monthly Sales Comparison")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()
# 5. Scatter Plot
plt.figure(figsize=(6, 4))
plt.scatter(temperature, sales)
plt.title("Scatter Plot - Temperature vs Sales")
plt.xlabel("Temperature (°C)")
plt.ylabel("Sales")
plt.show()
# 6. Histogram
plt.figure(figsize=(6, 4))
plt.hist(temperature, bins=5)
plt.title("Histogram - Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.show()
# 7. Pie Chart
plt.figure(figsize=(6, 4))
plt.pie(sales, labels=months, autopct='%1.1f%%')
plt.title("Pie Chart - Monthly Sales Distribution")
plt.show()


