import sqlite3
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

DB_PATH = "instance/app.db"

def get_training_data():
    """Fetch completed tasks with estimated and actual times from the DB."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    tasks = conn.execute("SELECT estimated_time, actual_time, category FROM tasks WHERE status = 'completed' AND estimated_time IS NOT NULL AND actual_time IS NOT NULL").fetchall()
    conn.close()

    if not tasks:
        return None
    
    df = pd.DataFrame(tasks, columns=["estimated_time", "actual_time", "category"])
    return df

def train_model():
    """Train a regression model on past tasks.""" 
    df = get_training_data()
    if df is None or df.empty:
        return None
    
    # Features: estimated_time + category (encoded)
    df = df.dropna()
    df = df[df["actual_time"] > 0]

    # One-hot encode category
    df = pd.get_dummies(df, columns=["category"], drop_first=True)

    x = df.drop(columns=["actual_time"])
    y = df["actual_time"]

    model = LinearRegression()
    model.fit(x,y)

    return model, x.columns

def predict_actual_time(estimated_time, category):

    """Predict actual time for a new task given estimated time + category."""
    model_data = train_model()
    if model_data is None:
        return None # Not enough data yet
    
    model, feature_columns = model_data

    # Build input vector
    input_data = {"estimated_time": [estimated_time]}
    for col in feature_columns:
        if col.startswith("category_"):
            input_data[col] = [1 if col == f"category_{category}" else 0]

    X_new = pd.DataFrame(input_data)
    # Add missing columns if category not seen before
    for col in feature_columns:
        if col not in X_new.columns:
            X_new[col] = 0

    prediction = model.predict(X_new)[0]
    return round(prediction, 2)

def evaluate_ai_performance():
    """Compate user estimates vs AI predictions vs actual times."""
    df = get_training_data()
    if df is None or df.empty:
        return None
    
    # One-hot encode categories
    df_encoded = pd.get_dummies(df, columns=["category"], drop_first=True)

    x = df_encoded.drop(columns=["actual_time"])
    y = df_encoded["actual_time"]

    model = LinearRegression()
    model.fit(x,y)

    # Predictions
    df["ai_prediction"] = model.predict(x)

    # Errors
    df["user_error"] = abs(df["estimated_time"] - df["actual_time"])
    df["ai_error"] = abs(df["ai_prediction"] - df["actual_time"])

    avg_user_error = df["user_error"].mean()
    avg_ai_error = df["ai_error"].mean()

    improvement = round(((avg_user_error - avg_ai_error)/ avg_user_error) * 100, 2) if avg_user_error > 0 else 0

    return {
        "avg_user_error": round(avg_user_error, 2),
        "avg_ai_error": round(avg_ai_error, 2),
        "improvement": improvement
    }