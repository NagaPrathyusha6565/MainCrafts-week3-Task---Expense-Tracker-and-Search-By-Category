import tkinter as tk
from tkinter import messagebox, scrolledtext
import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

# Add Expense
def add_expense():
    desc = desc_entry.get()
    amount = amount_entry.get()
    category = category_entry.get()

    if not desc or not amount or not category:
        messagebox.showerror("Error", "Please fill all fields!")
        return

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([desc, amount, category,
                         datetime.now().strftime("%Y-%m-%d")])

    messagebox.showinfo("Success", "Expense Added Successfully!")

    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)


# View Expenses
def view_expenses():
    output_text.delete(1.0, tk.END)

    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                output_text.insert(
                    tk.END,
                    f"Description: {row[0]}, Amount: ₹{row[1]}, "
                    f"Category: {row[2]}, Date: {row[3]}\n"
                )

    except FileNotFoundError:
        output_text.insert(tk.END, "No expenses found.\n")


# Search by Category
def search_category():
    category = category_entry.get()

    output_text.delete(1.0, tk.END)

    found = False

    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                if row[2].lower() == category.lower():
                    output_text.insert(
                        tk.END,
                        f"Description: {row[0]}, Amount: ₹{row[1]}, "
                        f"Date: {row[3]}\n"
                    )
                    found = True

        if not found:
            output_text.insert(
                tk.END,
                f"No expenses found for category '{category}'.\n"
            )

    except FileNotFoundError:
        output_text.insert(tk.END, "No expenses file found.\n")


# Monthly Total
def monthly_total():
    month = month_entry.get()
    total = 0

    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                if row[3].startswith(month):
                    total += float(row[1])

        output_text.delete(1.0, tk.END)
        output_text.insert(
            tk.END,
            f"Total Expense for {month}: ₹{total}"
        )

    except FileNotFoundError:
        output_text.insert(tk.END, "No expenses file found.\n")


# GUI Window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("700x500")

# Labels and Entries
tk.Label(root, text="Description").grid(row=0, column=0, padx=10, pady=5)
desc_entry = tk.Entry(root, width=30)
desc_entry.grid(row=0, column=1)

tk.Label(root, text="Amount").grid(row=1, column=0, padx=10, pady=5)
amount_entry = tk.Entry(root, width=30)
amount_entry.grid(row=1, column=1)

tk.Label(root, text="Category").grid(row=2, column=0, padx=10, pady=5)
category_entry = tk.Entry(root, width=30)
category_entry.grid(row=2, column=1)

tk.Label(root, text="Month (YYYY-MM)").grid(row=3, column=0, padx=10, pady=5)
month_entry = tk.Entry(root, width=30)
month_entry.grid(row=3, column=1)

# Buttons
tk.Button(root, text="Add Expense",
          command=add_expense, width=20).grid(row=4, column=0, pady=10)

tk.Button(root, text="View Expenses",
          command=view_expenses, width=20).grid(row=4, column=1)

tk.Button(root, text="Search Category",
          command=search_category, width=20).grid(row=5, column=0, pady=10)

tk.Button(root, text="Monthly Total",
          command=monthly_total, width=20).grid(row=5, column=1)

# Output Area
output_text = scrolledtext.ScrolledText(root, width=80, height=15)
output_text.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

root.mainloop()