from db import get_connection
from functools import reduce

# Add User
def add_user(name):
    con = get_connection()
    cur = con.cursor()
    cur.execute("INSERT INTO users(name) VALUES(%s)", (name,))
    con.commit()

# Add Expense
def add_expense(user_id, amount, category, desc, date):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO expenses(user_id,amount,category,description,date) VALUES(%s,%s,%s,%s,%s)",
        (user_id, amount, category, desc, date)
    )
    con.commit()

# View Expenses (JOIN)
def view_expenses(user_id):
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        SELECT u.name, e.amount, e.category, e.description, e.date
        FROM users u JOIN expenses e ON u.user_id = e.user_id
        WHERE u.user_id = %s
    """, (user_id,))
    return cur.fetchall()

# Filter Expenses
def filter_by_category(data, category):
    return list(filter(lambda x: x[2] == category, data))

def filter_by_date(data, date):
    return [d for d in data if str(d[4]) == date]

# Total (map + reduce)
def total_expense(data):
    return reduce(lambda a, b: a + b, map(lambda x: x[1], data), 0)

# Category-wise (dictionary comprehension)
def category_wise(data):
    categories = set([d[2] for d in data])
    return {cat: sum([d[1] for d in data if d[2] == cat]) for cat in categories}

# Highest Expense
def highest_expense(data):
    return reduce(lambda a, b: a if a[1] > b[1] else b, data)

# Monthly Report
def monthly_report(data):
    return {str(d[4])[:7]: sum([x[1] for x in data if str(x[4]).startswith(str(d[4])[:7])]) for d in data}