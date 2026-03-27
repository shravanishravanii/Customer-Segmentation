import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# -------- GLOBAL FILE --------
file_path = ""

# -------- SELECT FILE --------
def select_file():
    global file_path
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        file_label.config(text=file_path)

# -------- ANALYZE --------
def analyze():
    if not file_path:
        messagebox.showerror("Error", "Please select a file")
        return

    data = {
        "Age": [],
        "Gender": [],
        "Income": [],
        "Spending": [],
        "Frequency": [],
        "OnlinePreference": []
    }

    try:
        with open(file_path, "r") as file:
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
        messagebox.showerror("Error", "Invalid file format")
        return

    df = pd.DataFrame(data)

    k = min(3, len(df))
    kmeans = KMeans(n_clusters=k, random_state=42)
    df["Cluster"] = kmeans.fit_predict(df)

    # -------- DISPLAY RESULT --------
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, df.to_string())

    # -------- SHOW GRAPH --------
    plt.scatter(df["Income"], df["Spending"], c=df["Cluster"])
    plt.xlabel("Income")
    plt.ylabel("Spending")
    plt.title("Customer Segmentation")
    plt.show()


# -------- GUI SETUP --------
root = tk.Tk()
root.title("Customer Segmentation System")
root.geometry("700x600")

tk.Label(root, text="Upload Customer Data File (.txt)").pack(pady=10)

tk.Button(root, text="Select File", command=select_file).pack()

file_label = tk.Label(root, text="No file selected")
file_label.pack(pady=5)

tk.Button(root, text="Analyze", command=analyze, bg="green", fg="white").pack(pady=10)

tk.Label(root, text="Results:").pack()

result_box = tk.Text(root, height=20, width=80)
result_box.pack()

root.mainloop()