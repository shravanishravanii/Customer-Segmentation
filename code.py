import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# -------- READ FILE --------
file_name = input("Enter file name (e.g., customers.txt): ")

data = {
    "Age": [],
    "Gender": [],
    "Income": [],
    "Spending": [],
    "Frequency": [],
    "OnlinePreference": []
}

try:
    with open(file_name, "r") as file:
        for line in file:
            values = line.strip().split(",")

            age = int(values[0])
            gender = values[1].upper()
            income = int(values[2])
            spending = int(values[3])
            freq = int(values[4])
            online = int(values[5])

            data["Age"].append(age)
            data["Gender"].append(1 if gender == "M" else 0)
            data["Income"].append(income)
            data["Spending"].append(spending)
            data["Frequency"].append(freq)
            data["OnlinePreference"].append(online)

except:
    print("Error reading file. Check format.")
    exit()

# -------- CREATE DATAFRAME --------
df = pd.DataFrame(data)

# -------- K-MEANS --------
k = min(3, len(df))
kmeans = KMeans(n_clusters=k, random_state=42)
df["Cluster"] = kmeans.fit_predict(df)

# -------- OUTPUT --------
print("\nCustomer Segmentation Result:\n")
print(df)

# -------- CLUSTER INSIGHTS --------
print("\nCluster Insights:\n")

for i in range(k):
    cluster_data = df[df["Cluster"] == i]

    print(f"Cluster {i}:")
    print(f" Avg Income: {cluster_data['Income'].mean():.2f}")
    print(f" Avg Spending: {cluster_data['Spending'].mean():.2f}")
    print(f" Avg Frequency: {cluster_data['Frequency'].mean():.2f}")

    if cluster_data["Spending"].mean() > 50:
        print(" → High Value Customers 🔥")
    elif cluster_data["Spending"].mean() > 30:
        print(" → Moderate Customers 🙂")
    else:
        print(" → Budget Customers 💰")
    print()

# -------- VISUALIZATION --------
plt.scatter(df["Income"], df["Spending"], c=df["Cluster"])
plt.xlabel("Income (Lakhs)")
plt.ylabel("Spending (Thousands)")
plt.title("Retail Customer Segmentation")
plt.show()