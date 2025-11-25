import pandas as pd
import os
from datetime import datetime

CSV_FILE = "expenses.csv"

# Ensure file exists
def ensure_file():
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])
        df.to_csv(CSV_FILE, index=False)

def add_expense():
    date_str = input("Date (YYYY-MM-DD) [today]: ").strip()
    if not date_str:
        date_str = datetime.today().strftime("%Y-%m-%d")

    category = input("Category (Food, Travel, Bills etc): ").strip() or "General"
    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    description = input("Description (optional): ").strip()

    df = pd.read_csv(CSV_FILE)
    new_row = pd.DataFrame([{
        "Date": date_str,
        "Category": category,
        "Amount": amount,
        "Description": description
    }])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    print("✅ Expense added successfully!")

def show_all():
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("No expenses found.")
        return
    print("\n--- All Expenses ---")
    print(df.to_string(index=False))

def monthly_summary():
    month = input("Enter month (YYYY-MM) [this month]: ").strip()
    if not month:
        month = datetime.today().strftime("%Y-%m")

    df = pd.read_csv(CSV_FILE)
    df['Month'] = pd.to_datetime(df['Date']).dt.to_period('M').astype(str)
    df_month = df[df['Month'] == month]

    if df_month.empty:
        print("No records found for this month.")
        return

    summary = df_month.groupby('Category')['Amount'].sum().reset_index()
    total = summary['Amount'].sum()
    print(f"\n📅 Expense Summary for {month}:")
    print(summary.to_string(index=False))
    print(f"\nTotal Spent: ₹{total:.2f}")

def export_to_excel():
    month = input("Enter month to export (YYYY-MM) [this month]: ").strip()
    if not month:
        month = datetime.today().strftime("%Y-%m")

    df = pd.read_csv(CSV_FILE)
    df['Month'] = pd.to_datetime(df['Date']).dt.to_period('M').astype(str)
    df_month = df[df['Month'] == month]

    if df_month.empty:
        print("No data for that month.")
        return

    filename = f"Expense_Report_{month}.xlsx"
    with pd.ExcelWriter(filename, engine="openpyxl") as writer:
        df_month.to_excel(writer, index=False, sheet_name="Expenses")
        summary = df_month.groupby('Category')['Amount'].sum().reset_index()
        summary.to_excel(writer, index=False, sheet_name="Summary")
    print(f"✅ Excel report exported: {filename}")

def search_category():
    cat = input("Enter category to search: ").strip().lower()
    df = pd.read_csv(CSV_FILE)
    results = df[df['Category'].str.lower() == cat]
    if results.empty:
        print("No records found for that category.")
    else:
        print(results.to_string(index=False))

def menu():
    ensure_file()
    while True:
        print("\n--- Personal Expense Tracker (Pandas + Excel) ---")
        print("1. Add Expense")
        print("2. Show All Expenses")
        print("3. Monthly Summary")
        print("4. Search by Category")
        print("5. Export Monthly Report to Excel")
        print("0. Exit")

        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_all()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            search_category()
        elif choice == "5":
            export_to_excel()
        elif choice == "0":
            print("👋 Exiting...")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    menu() 