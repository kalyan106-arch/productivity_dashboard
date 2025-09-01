import sqlite3

def get_db_connection():
    conn = sqlite3.connect("instance/app.db", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

seed_tasks = [
    # Work (6)
    {"user_id": 1, "title": "Write report", "category": "Work", "deadline": "2025-09-01", "estimated_time": 60, "actual_time": 80, "status": "completed"},
    {"user_id": 1, "title": "Team meeting", "category": "Work", "deadline": "2025-09-02", "estimated_time": 30, "actual_time": 35, "status": "completed"},
    {"user_id": 1, "title": "Code review", "category": "Work", "deadline": "2025-09-03", "estimated_time": 90, "actual_time": 100, "status": "completed"},
    {"user_id": 1, "title": "Prepare presentation", "category": "Work", "deadline": "2025-09-04", "estimated_time": 120, "actual_time": 140, "status": "completed"},
    {"user_id": 1, "title": "Reply to emails", "category": "Work", "deadline": "2025-09-05", "estimated_time": 20, "actual_time": 25, "status": "completed"},
    {"user_id": 1, "title": "Plan sprint tasks", "category": "Work", "deadline": "2025-09-06", "estimated_time": 60, "actual_time": 70, "status": "completed"},

    # Study (6)
    {"user_id": 1, "title": "Read ML chapter", "category": "Study", "deadline": "2025-09-01", "estimated_time": 45, "actual_time": 60, "status": "completed"},
    {"user_id": 1, "title": "Solve math problems", "category": "Study", "deadline": "2025-09-04", "estimated_time": 120, "actual_time": 150, "status": "completed"},
    {"user_id": 1, "title": "Watch lecture", "category": "Study", "deadline": "2025-09-05", "estimated_time": 60, "actual_time": 55, "status": "completed"},
    {"user_id": 1, "title": "Take notes", "category": "Study", "deadline": "2025-09-06", "estimated_time": 40, "actual_time": 50, "status": "completed"},
    {"user_id": 1, "title": "Practice coding", "category": "Study", "deadline": "2025-09-07", "estimated_time": 90, "actual_time": 110, "status": "completed"},
    {"user_id": 1, "title": "Revise algorithms", "category": "Study", "deadline": "2025-09-08", "estimated_time": 60, "actual_time": 75, "status": "completed"},

    # Personal (6)
    {"user_id": 1, "title": "Grocery shopping", "category": "Personal", "deadline": "2025-09-01", "estimated_time": 30, "actual_time": 40, "status": "completed"},
    {"user_id": 1, "title": "Laundry", "category": "Personal", "deadline": "2025-09-02", "estimated_time": 20, "actual_time": 25, "status": "completed"},
    {"user_id": 1, "title": "Clean room", "category": "Personal", "deadline": "2025-09-03", "estimated_time": 45, "actual_time": 50, "status": "completed"},
    {"user_id": 1, "title": "Call family", "category": "Personal", "deadline": "2025-09-04", "estimated_time": 15, "actual_time": 20, "status": "completed"},
    {"user_id": 1, "title": "Cook dinner", "category": "Personal", "deadline": "2025-09-05", "estimated_time": 60, "actual_time": 70, "status": "completed"},
    {"user_id": 1, "title": "Pay bills", "category": "Personal", "deadline": "2025-09-06", "estimated_time": 30, "actual_time": 35, "status": "completed"},

    # Fitness (6)
    {"user_id": 1, "title": "Gym workout", "category": "Fitness", "deadline": "2025-09-01", "estimated_time": 60, "actual_time": 70, "status": "completed"},
    {"user_id": 1, "title": "Jogging", "category": "Fitness", "deadline": "2025-09-02", "estimated_time": 30, "actual_time": 28, "status": "completed"},
    {"user_id": 1, "title": "Yoga", "category": "Fitness", "deadline": "2025-09-03", "estimated_time": 45, "actual_time": 50, "status": "completed"},
    {"user_id": 1, "title": "Cycling", "category": "Fitness", "deadline": "2025-09-04", "estimated_time": 50, "actual_time": 55, "status": "completed"},
    {"user_id": 1, "title": "Stretching", "category": "Fitness", "deadline": "2025-09-05", "estimated_time": 20, "actual_time": 25, "status": "completed"},
    {"user_id": 1, "title": "Swimming", "category": "Fitness", "deadline": "2025-09-06", "estimated_time": 60, "actual_time": 65, "status": "completed"},

    # Other (6)
    {"user_id": 1, "title": "Car wash", "category": "Other", "deadline": "2025-09-01", "estimated_time": 40, "actual_time": 50, "status": "completed"},
    {"user_id": 1, "title": "Doctor appointment", "category": "Other", "deadline": "2025-09-02", "estimated_time": 30, "actual_time": 45, "status": "completed"},
    {"user_id": 1, "title": "Buy gifts", "category": "Other", "deadline": "2025-09-03", "estimated_time": 60, "actual_time": 70, "status": "completed"},
    {"user_id": 1, "title": "Bank visit", "category": "Other", "deadline": "2025-09-04", "estimated_time": 25, "actual_time": 30, "status": "completed"},
    {"user_id": 1, "title": "Organize desk", "category": "Other", "deadline": "2025-09-05", "estimated_time": 30, "actual_time": 35, "status": "completed"},
    {"user_id": 1, "title": "Attend webinar", "category": "Other", "deadline": "2025-09-06", "estimated_time": 90, "actual_time": 100, "status": "completed"},
]

def seed_database():
    conn = get_db_connection()
    existing = conn.execute("SELECT COUNT(*) as count FROM tasks").fetchone()["count"]

    if existing == 0:
        for task in seed_tasks:
            conn.execute("""
                INSERT INTO tasks (user_id, title, category, deadline, estimated_time, actual_time, status)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                task["user_id"],
                task["title"],
                task["category"],
                task["deadline"],
                task["estimated_time"],
                task["actual_time"],
                task["status"]
            ))
        conn.commit()
        print("✅ Seed data (30 tasks) inserted successfully!")
    else:
        print("ℹ️ Database already has tasks. Skipping seeding.")
    conn.close()

if __name__ == "__main__":
    seed_database()
