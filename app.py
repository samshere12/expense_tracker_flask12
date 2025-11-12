from flask import Flask, render_template, request, redirect, url_for
import csv, os

app = Flask(__name__)

# CSV file path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, 'expenses.csv')


# ---------- Utility Functions ----------
def ensure_csv():
    if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
        with open(FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['name', 'amount', 'description'])

def read_expenses():
    expenses = []
    with open(FILE, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                amount = float(row['amount'])
            except:
                amount = 0.0
            expenses.append({
                'name': row['name'],
                'amount': amount,
                'description': row['description']
            })
    return expenses

def write_expenses(expenses):
    with open(FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'amount', 'description'])
        for e in expenses:
            writer.writerow([e['name'], e['amount'], e['description']])

def add_expense(name, amount, description):
    with open(FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([name, amount, description])

def delete_expense(index):
    expenses = read_expenses()
    if 0 <= index < len(expenses):
        del expenses[index]
        write_expenses(expenses)


# ---------- Routes ----------
@app.route('/')
def index():
    ensure_csv()
    expenses = read_expenses()
    total = sum(e['amount'] for e in expenses)
    return render_template('index.html', expenses=expenses, total=total)

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    amount = request.form.get('amount')
    description = request.form.get('description')
    if name and amount:
        try:
            amount = float(amount)
        except:
            amount = 0.0
        add_expense(name, amount, description)
    return redirect(url_for('index'))

@app.route('/delete/<int:index>', methods=['POST'])
def delete(index):
    delete_expense(index)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
