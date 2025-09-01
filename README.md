**📊 AI Productivity Dashboard**

## AI Productivity Dashboard is a lightweight web application built with Flask that helps you:

✅ Manage tasks with deadlines and categories

📊 Track productivity with interactive charts

🤖 Get AI-powered predictions for actual task duration

🔐 Stay secure with user authentication (Register/Login/Logout)

📦 Features

🔐 Authentication — Secure register/login system with password hashing.

📝 Task Management (CRUD) — Add, edit, delete, and mark tasks as completed.

📊 Analytics Dashboard — Visual insights using Chart.js:

Task distribution by status (Pie chart)

Tasks by category (Bar chart)

Completed tasks over time (Line chart)

🤖 AI Integration —

Real-time prediction of actual task duration using Linear Regression

AI vs User error comparison with accuracy improvement percentage

🎨 Responsive UI — Built with Bootstrap for a clean, modern design.

🚀 Setup
1. Clone this repository
git clone <your-repo-url>
cd ai-productivity-dashboard

2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the app
flask run


Open your browser at 👉 http://127.0.0.1:5000

🛠️ Usage

Register a new user

Login to your account

Add a task → AI suggests how long it may actually take

Edit task → mark it completed and log actual time

View Analytics → explore productivity charts + AI performance

📷 Example
🔹 Task Creation with AI Suggestion
Task Title: Write CS50 Final Project Report
Estimated Time: 60 minutes
💡 AI Suggestion: ~75 minutes

🔹 Analytics Dashboard

🥧 Task Status Distribution

📊 Tasks by Category

📈 Completed Tasks Over Time

🤖 AI vs User Error Comparison

🤖 How AI Works

Trains a Linear Regression model dynamically on your completed tasks

Features: estimated_time, category

Target: actual_time

Compares User estimates vs AI predictions and shows % improvement

🔐 Security

Passwords stored using Werkzeug hash (never in plain text).

User sessions handled securely with Flask-Session.

👤 Author

Kalyan Koushik
AI Enthusiast & Future ML Engineer

🎓 CS50

This was my CS50 Final Project. 🚀