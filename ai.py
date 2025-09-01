import sqlite3
import pandas as pd
from sklearn.linear_model import LinearRegression

model = None  # global model variable


def train_model():
    """
    Train the AI model using completed tasks from the database.
    Requires at least 5 completed tasks with actual_time.
    """
    global model
    try:
        conn = sqlite3.connect("instance/app.db")
        df = pd.read_sql_query(
            "SELECT estimated_time, actual_time FROM tasks WHERE actual_time IS NOT NULL",
            conn,
        )
        conn.close()

        if len(df) >= 5:  # ✅ require at least 5 completed tasks
            X = df[["estimated_time"]]
            y = df["actual_time"]
            model = LinearRegression().fit(X, y)
            print("✅ AI model trained successfully with", len(df), "tasks.")
        else:
            model = None
            print("⚠️ Not enough data to train AI model (need at least 5 tasks).")

    except Exception as e:
        model = None
        print("⚠️ AI training failed:", e)


def predict_actual_time(estimated_time, category=None):
    """
    Predict actual time based on estimated_time (and category in future).
    Falls back to a simple +10% rule if model is not trained.
    """
    if model:
        try:
            prediction = model.predict([[estimated_time]])[0]
            return max(1, round(prediction))  # no negative or 0 times
        except Exception as e:
            print("⚠️ Prediction failed:", e)
            return int(estimated_time * 1.1)
    else:
        # Fallback: estimated time + 10%
        return int(estimated_time * 1.1)


def evaluate_ai_performance():
    """
    Compare AI predictions vs user estimates using completed tasks.
    Returns average user error, AI error, and % improvement.
    """
    try:
        conn = sqlite3.connect("instance/app.db")
        df = pd.read_sql_query(
            "SELECT estimated_time, actual_time FROM tasks WHERE actual_time IS NOT NULL",
            conn,
        )
        conn.close()

        if len(df) < 5:
            return None  # not enough data for meaningful stats

        # User error = difference between estimated and actual
        user_error = abs(df["actual_time"] - df["estimated_time"]).mean()

        # AI error = difference between actual and AI prediction
        if model:
            ai_preds = model.predict(df[["estimated_time"]])
            ai_error = abs(df["actual_time"] - ai_preds).mean()
        else:
            ai_error = abs(df["actual_time"] - (df["estimated_time"] * 1.1)).mean()

        improvement = max(0, round((user_error - ai_error) / user_error * 100, 2))

        return {
            "avg_user_error": round(user_error, 2),
            "avg_ai_error": round(ai_error, 2),
            "improvement": improvement,
        }

    except Exception as e:
        print("⚠️ AI evaluation failed:", e)
        return None


# ✅ Train once when app starts
train_model()
