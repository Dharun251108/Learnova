from flask import Flask, render_template, request, redirect, session, flash, g, abort
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "super_secret_key_fallback")
DATABASE = "users.db"

# ================= DATABASE =================
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db:
        db.close()

def init_db():
    with app.app_context():
        db = get_db()

        db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                password TEXT
            )
        ''')

        # ✅ Check if user exists
        user = db.execute("SELECT * FROM users WHERE username=?", ("Darun",)).fetchone()

        if not user:
            db.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                ("Dharun", generate_password_hash("Dharun123"))
            )
            db.commit()

        db.commit()

# ================= AUTH =================
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return wrapper

@app.route('/')
def home():
    return redirect('/login')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        db = get_db()
        user = db.execute("SELECT * FROM users WHERE username=?",
                          (request.form['username'],)).fetchone()

        if user and check_password_hash(user['password'], request.form['password']):
            session['user'] = user['username']
            return redirect('/dashboard')

        flash("Invalid login")

    return render_template('login.html')

@app.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        try:
            db = get_db()
            db.execute("INSERT INTO users VALUES (NULL, ?, ?)",
                       (request.form['username'],
                        generate_password_hash(request.form['password'])))
            db.commit()
            return redirect('/login')
        except:
            flash("User exists")

    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# ================= DASHBOARD =================
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', user=session.get('user'))

# Initialize DB on startup (works with both flask run and gunicorn)
init_db()

# ================= SAFE RENDER =================
def safe(path):
    full_path = "templates/" + path
    print("Looking for:", full_path)   # 👈 add this line

    if not os.path.exists(full_path):
        return f"File NOT found: {full_path}"

    return render_template(path)

# ================= ENGLISH =================
@app.route('/english')
@login_required
def english():
    return safe('english.html')

@app.route('/english/<page>')
@login_required
def english_pages(page):
    return safe(f'english/{page}.html')

# ================= PYTHON =================
@app.route('/python')
@login_required
def python():
    return safe('python.html')

@app.route('/python/<page>')
@login_required
def python_pages(page):
    return safe(f'python/{page}.html')

# ================= GAMES =================
@app.route('/games')
@login_required
def games():
    return safe('games.html')

@app.route('/tictactoe')
@login_required
def ttt():
    return safe('games/tictactoe.html')

@app.route('/snake')
@login_required
def snake():
    return safe('games/snake.html')

@app.route('/rps')
@login_required
def rps():
    return safe('games/rps.html')

@app.route('/chess')
@login_required
def chess():
    return safe('games/chess.html')

@app.route('/ludo')
@login_required
def ludo():
    return safe('games/ludo.html')

# ================= TOOLS =================
@app.route('/tools')
@login_required
def tools():
    return safe('tools.html')

@app.route('/calculator')
@login_required
def calculator():
    return safe('tools/calculator.html')

@app.route('/currency')
@login_required
def currency():
    return safe('tools/currency.html')

@app.route('/checklist')
@login_required
def checklist():
    return safe('tools/checklist.html')

# ================= BUILDER =================
@app.route('/builder')
@login_required
def builder_menu():
    # This renders the main menu you just shared
    return render_template('bulider.html') 

@app.route('/pc')
@login_required
def pc_builder():
    # This renders the specific PC builder page
    return render_template('bulider/pc.html')

@app.route('/ps')
@login_required
def ps_builder():
    # This renders the specific PS builder page
    return render_template('bulider/ps.html')

# ================= RUN =================
if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=port)