import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from database import add_expense, get_expense, clear_expenses
from datetime import date

st.title("Expense Tracker")

categories = ["Food", "Travel", "Shopping", "Bills", "Other"]
category = st.selectbox("Category", categories)

amount_input = st.text_input("Amount")
try:
    amount = float(amount_input) if amount_input else 0.0
except ValueError:
    st.error("Please enter a valid number for amount")
    amount = 0.0

expense_date = st.date_input("Date", value=date.today())
notes = st.text_area("Notes")

if st.button("Add Expense"):
    if amount > 0 and category:
        add_expense(category, amount, expense_date, notes)
        st.success("Expense added successfully!")
    else:
        st.error("Please enter a valid amount and select category")

if st.button("Clear All Expenses"):
    clear_expenses() 
    st.success("All expenses cleared!")

data = get_expense()
if data:
    df = pd.DataFrame(data, columns=["ID", "Category", "Amount", "Date", "Notes"])
    df["Amount"] = df["Amount"].astype(float)
    df["Date"] = pd.to_datetime(df["Date"])
    
    st.subheader("All Expenses")
    st.dataframe(df)
    st.write("Total Expenses:", df["Amount"].sum())
    
    category_totals = df.groupby("Category")["Amount"].sum()
    fig, ax = plt.subplots()
    ax.pie(category_totals, labels=category_totals.index, autopct="%1.1f%%", startangle=90)
    ax.axis("equal")
    st.subheader("Expenses by Category")
    st.pyplot(fig)
else:
    st.info("No expenses found. Add some to see the table and chart.")
