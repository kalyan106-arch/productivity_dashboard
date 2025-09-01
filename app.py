from flask import Flask, render_template, request, redirect, session, url_for, g, flash, jsonify
from flask_session import Session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from datetime import datetime, timedelta
from collections import Counter
from ai import predict_actual_time, evaluate_ai_performance
from seed import seed_database

app = Flask(__name__)
app.secret_key = "supersecretkey" 

# Configure session
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Database helper
def get_db_connection():
    conn = sqlite3.connect("instance/app.db", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

# Home route
@app.route('/')
def index():
    if "user_id" in session:
        return redirect("/tasks")
    return render_template("index.html")

# Register route
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # Check for missing fields
        if not username or not password or not confirm_password:
            flash("All fields are required!", "danger")
            return redirect("/register")

        # Check password match
        if password != confirm_password:
            flash("Passwords do not match!", "danger")
            return redirect("/register")

        # Hash the password
        hash_pw = generate_password_hash(password)

        conn = get_db_connection()
        try:
            conn.execute(
                "INSERT INTO users (username, hash) VALUES (?, ?)",
                (username, hash_pw)
            )
            conn.commit()
        except:
            conn.close()
            flash("Username already exists!", "danger")
            return redirect("/register")

        conn.close()
        flash("Account created successfully! Please login.", "success")
        return redirect("/login")

    return render_template("register.html")

# Login route
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        conn.close()

        if user is None:
            flash("User doesn't exist. Please register first!", "danger")
            return redirect(url_for("login"))

        if not check_password_hash(user["hash"], password):
            flash("Incorrect password. Try again!", "danger")
            return redirect(url_for("login"))
            
        session.clear()
        session["user_id"] = user["id"]
        flash("Welcome back!", "success")
        return redirect(url_for("tasks"))
    
    return render_template("login.html")

# Logout route
@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect("/")

# Tasks route
@app.route("/tasks")
def tasks():
    if "user_id" not in session:
        return redirect("/login")
     
    conn = get_db_connection()
    user = conn.execute("SELECT username FROM users WHERE id = ?", (session["user_id"],)).fetchone()
    tasks = conn.execute("SELECT * FROM tasks WHERE user_id = ?", (session["user_id"],)).fetchall()
    conn.close()

    # ✅ Convert deadlines to datetime.date
    tasks = [dict(t) for t in tasks]  # convert Row objects to dicts
    for t in tasks:
        if t["deadline"]:
            t["deadline"] = datetime.strptime(t["deadline"], "%Y-%m-%d").date()

    total = len(tasks)
    pending = len([t for t in tasks if t['status'] == "pending"])
    in_progress = len([t for t in tasks if t['status'] == "in-progress"])
    completed = len([t for t in tasks if t['status'] == "completed"])

    return render_template(
        "tasks.html", 
        tasks=tasks, 
        username=user["username"], 
        now=datetime.now().date(),
        total=total,
        pending=pending,
        in_progress=in_progress,
        completed=completed
    )

# add task route
@app.route("/tasks/add", methods=["GET", "POST"])
def add_task():
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))

    ai_prediction = None   # <-- Define it here so it always exists

    if request.method == "POST":
        title = request.form.get("title")
        category = request.form.get("category")
        deadline = request.form.get("deadline")
        estimated_time = request.form.get("estimated_time")

        if not title:
            flash("Task title is required!", "danger")
            return redirect(url_for("add"))

        if estimated_time:
            ai_prediction = predict_actual_time(int(estimated_time), category)

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO tasks (user_id, title, category, deadline, estimated_time) VALUES (?, ?, ?, ?, ?)",
            (session["user_id"], title, category, deadline, estimated_time),
        )
        conn.commit()
        conn.close()

        flash("Task added successfully!", "success")
        return redirect(url_for("tasks"))

    # Pass ai_prediction whether GET or POST
    return render_template("add_task.html", ai_prediction=ai_prediction)

# Edit task route
@app.route("/tasks/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))
    
    conn = get_db_connection()
    task = conn.execute("SELECT * FROM tasks WHERE id = ? AND user_id = ?", (task_id, session["user_id"])).fetchone()

    if task is None:
        conn.close()
        flash("Task not found!", "danger")
        return redirect(url_for("tasks"))
    
    if request.method == "POST":
        title = request.form["title"]
        category = request.form.get("category")
        deadline = request.form.get("deadline")
        estimated_time = request.form.get("estimated_time")
        status = request.form.get("status")
        actual_time = request.form.get("actual_time") if status == "completed" else None

        conn.execute("""
            UPDATE tasks
            SET title = ?, category = ?, deadline = ?, estimated_time = ?, status = ?, actual_time=?
            WHERE id = ? AND user_id = ?
        """, (title, category, deadline, estimated_time, status, actual_time, task_id, session["user_id"]))
        conn.commit()
        conn.close()

        flash("Task updated successfully!", "success")
        return redirect(url_for("tasks"))
    
    conn.close()
    return render_template("edit_task.html", task=task)

# Delete task route
@app.route("/tasks/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))
    
    conn = get_db_connection()
    conn.execute("DELETE FROM tasks WHERE id = ? AND user_id = ?", (task_id, session["user_id"]))
    conn.commit()
    conn.close()

    flash("Task deleted successfully!", "info")
    return redirect(url_for("tasks"))

# analytics route
@app.route("/analytics")
def analytics():
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))

    conn = get_db_connection() 
    tasks = conn.execute("SELECT * FROM tasks WHERE user_id = ?", (session["user_id"],)).fetchall()
    conn.close()

    # Count tasks by status
    pending = len([t for t in tasks if t["status"] == "pending"])
    in_progress = len([t for t in tasks if t["status"] == "in-progress"])
    completed = len([t for t in tasks if t["status"] == "completed"])

    # Count tasks by category
    categories = {}
    for t in tasks:
        cat = t["category"] if t["category"] else "Uncategorized"
        categories[cat] = categories.get(cat, 0) + 1

    # Completed tasks by date
    completed_dates = [t["deadline"] for t in tasks if t["status"] == "completed" and t["deadline"]]
    completed_counter = Counter(completed_dates)
    completed_labels = list(completed_counter.keys())
    completed_counts = list(completed_counter.values())

    # Summary stats
    today = datetime.now().date()
    week_start = today - timedelta(days=7)

    completed_this_week = sum(
        1 for t in tasks
        if t["status"] == "completed" and t["deadline"] and datetime.strptime(t['deadline'], "%Y-%m-%d").date() >= week_start
    )

    overdue_tasks = sum(
        1 for t in tasks
        if t["status"] != "completed" and t["deadline"] and datetime.strptime(t["deadline"], "%Y-%m-%d").date() < today
    )

    # AI performance
    ai_stats = evaluate_ai_performance()

    return render_template(
        "analytics.html", 
        pending=pending, 
        in_progress=in_progress, 
        completed=completed, 
        categories=categories,
        completed_labels=completed_labels,
        completed_counts=completed_counts,
        completed_this_week=completed_this_week,
        overdue_tasks=overdue_tasks,
        total=len(tasks),
        ai_stats=ai_stats
    )
        
# Predict route
@app.route("/predict", methods=["POST"])
def predict():
    if "user_id" not in session:
        return jsonify(({"error": "Unauthorized"})), 401
    
    data = request.get_json()
    estimated_time = data.get("estimated_time")
    category = data.get("category")

    if not estimated_time:
        return jsonify({"error": "Missing estimated_time"}), 400
    
    ai_prediction = predict_actual_time(int(estimated_time), category)
    if ai_prediction:
        return jsonify({"prediction": ai_prediction})
    else:
        return jsonify({"prediction": None})

@app.before_request
def load_logged_in_user():
    if "user_id" in session:
        conn = get_db_connection()
        user = conn.execute("SELECT username FROM users WHERE id = ?", (session["user_id"],)).fetchone()
        conn.close()
        g.username = user["username"] if user else None
    else:
        g.username = None


if __name__ == "__main__":
    seed_database()
    app.run(debug=True)