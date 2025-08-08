from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import csv

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # 🔐 Replace with a real secret key

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Dummy user setup (replace with real database later)
class User(UserMixin):
    def __init__(self, id, email, password):
        self.id = id
        self.email = email
        self.password = password

# Add your login credentials here
users = {}
next_user_id = 1


@login_manager.user_loader
def load_user(user_id):
    for user in users.values():
        if user.id == int(user_id):
            return user
    return None

# 🔐 Login Page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        user = users.get(email)
        if user and user.password == password:
            login_user(user)
            return redirect(url_for("home"))
        return "❌ Invalid credentials. Try again."
    return render_template("login.html")

# 🚪 Logout
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

# 🏠 Home – protected
@app.route("/", methods=["GET", "POST"])
@login_required
def home():
    FILENAME = "accounting_by_category.csv"

    if request.method == "POST":
        date = request.form["date"]
        category = request.form["category"]
        income = float(request.form["income"])
        expenses = float(request.form["expenses"])
        profit = income - expenses

        with open(FILENAME, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([date, category, income, expenses, profit])
        return redirect("/")

    entries = []
    dates = []
    profits = []

    try:
        with open(FILENAME, newline='') as file:
            reader = csv.reader(file)
            headers = next(reader)
            for row in reader:
                entries.append(row)
                dates.append(row[0])
                profits.append(float(row[4]))
    except FileNotFoundError:
        headers = ["Date", "Category", "Income", "Expenses", "Profit"]

    return render_template("index.html", headers=headers, entries=entries, dates=dates, profits=profits)

@app.route("/register", methods=["GET", "POST"])
def register():
    global next_user_id
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        if email in users:
            return "❌ Email already registered."

        new_user = User(id=next_user_id, email=email, password=password)
        users[email] = new_user
        next_user_id += 1

        login_user(new_user)
        return redirect(url_for("home"))

    return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)

        


