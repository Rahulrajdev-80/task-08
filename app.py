from flask import Flask, render_template, request, redirect
from models.expense import Expense

app = Flask(__name__)
exp = Expense()

# HOME PAGE
@app.route('/')
def home():
    users = exp.get_users()
    return render_template('index.html', users=users)


# ADD USER
@app.route('/add_user', methods=['POST'])
def add_user():
    name = request.form.get('name')

    if not name:
        return "❌ Name is required!"

    exp.create_user(name)
    return redirect('/')


# ADD EXPENSE (✅ FIXED)
@app.route('/add_expense', methods=['POST'])
def add_expense():
    user_id = request.form.get('user_id')
    amount = request.form.get('amount')

    # ✅ Validation
    if not user_id or not amount:
        return "❌ Please fill all required fields!"

    try:
        user_id = int(user_id)
        amount = float(amount)
    except ValueError:
        return "❌ Invalid input! Enter valid numbers."

    category = request.form.get('category')
    desc = request.form.get('description')
    date = request.form.get('date')

    if not category or not desc or not date:
        return "❌ All fields are required!"

    # ✅ Add expense
    exp.add_expense(user_id, amount, category, desc, date)

    return redirect('/')


# VIEW EXPENSES
@app.route('/view/<int:user_id>')
def view(user_id):
    data = exp.view_expenses(user_id)
    return render_template('view.html', data=data)


if __name__ == "__main__":
    app.run(debug=True)