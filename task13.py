
import matplotlib.pyplot as plt

# Sample data
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 180, 220]

# Create a bar chart
plt.bar(months, sales)

# Add title and labels
plt.title("Monthly Sales Chart")
plt.xlabel("Months")
plt.ylabel("Sales")

# Display chart
plt.show()
