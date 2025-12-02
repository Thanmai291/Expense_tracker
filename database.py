import mysql.connector
def connect_db():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "1234",
        database = "expense_tracker"
    )
def add_expense(category, amount, date, notes):
    conn = connect_db()
    cursor = conn.cursor()
    query = "INSERT INTO expenses(category,amount,date,notes) VALUES (%s, %s, %s, %s)"
    cursor.execute(query,(category, amount, date, notes))
    conn.commit()
    conn.close()
def get_expense():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses")
    data = cursor.fetchall()
    conn.close()
    return data
def clear_expenses():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses")
    conn.commit()
    conn.close()
