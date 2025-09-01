# 🧠 AI Productivity Dashboard  

#### Video Demo: <URL HERE>  
#### Author: Kalyan Koushik  
#### GitHub Username: kalyan106  
#### edX Username: (your edX username)  
#### Location: Hyderabad, India  
#### Date Recorded: (dd-mm-yyyy)  

---

## 📌 Description  

**AI Productivity Dashboard** is a lightweight but powerful web application built with Flask, SQLite, and Bootstrap. The project’s main goal is to help users **manage tasks efficiently**, track their **productivity visually**, and receive **AI-powered time predictions** for tasks.  

This project combines **task management (CRUD operations)** with a **visual analytics dashboard** and a basic **AI prediction engine**. It draws inspiration from real-world productivity apps but keeps things simple enough to showcase my skills learned during CS50x.  

The app allows users to:  
- Register/Login securely with password hashing  
- Add, edit, delete, and mark tasks as completed  
- Assign categories, deadlines, and estimated completion times  
- View their productivity with interactive charts (pie chart, bar chart, line chart)  
- Compare their own time estimation error against AI predictions  

By combining web development fundamentals with a small dose of AI, this project demonstrates both **CS50-style problem-solving** and my own extensions into **data-driven productivity tools**.  

---

## 🎯 Features  

### 🔑 Authentication  
- Register and login with secure password hashing (using Werkzeug).  
- Session management handled by Flask-Session.  
- Logout clears session and ensures data privacy.  

### 📋 Task Management (CRUD)  
- Add tasks with a title, category, deadline, and estimated time.  
- Edit tasks to update status, deadline, or add actual completion time.  
- Delete tasks if no longer relevant.  
- Tasks are linked to individual users for privacy.  

### 📊 Analytics Dashboard  
The analytics page gives insights into productivity using **Chart.js**:  
1. **Task Status Distribution** (Pie chart) – Pending vs In Progress vs Completed.  
2. **Tasks by Category** (Bar chart) – Work, Study, Personal, etc.  
3. **Completed Tasks Over Time** (Line chart) – Shows long-term productivity.  
4. **User vs AI Estimation Error** – Average error for users compared to AI’s predictions.  

### 🤖 AI Integration  
The AI component is kept lightweight but useful:  
- Uses historical data from tasks.  
- Predicts **actual task completion time** based on category and estimated time.  
- Compares **average user error** vs **average AI error**.  
- Displays how much the AI improves accuracy (percentage).  

This feature demonstrates **machine learning basics** without over-complicating the project.  

### 🎨 Responsive UI  
- Built with **Bootstrap 5** for a modern look.  
- Mobile and desktop-friendly layout.  
- Clean cards, forms, and alerts to make navigation simple.  

---

## 📂 Project Structure  

Here’s what each file does:  

- **`project.py`** → The main Flask app. Handles routes, authentication, task CRUD operations, analytics, and prediction API.  
- **`ai.py`** → AI helper functions. Contains `predict_actual_time()` and `evaluate_ai_performance()`. Uses simple regression and error analysis.  
- **`seed.py`** → Script to seed the database with ~30 sample tasks for testing/training AI.  
- **`requirements.txt`** → Python dependencies needed to run the project.  
- **`README.md`** → Project documentation (this file).  
- **`.gitignore`** → Excludes virtual environment, cache files, and local database from GitHub.  
- **`instance/app.db`** → SQLite database (ignored in git, generated locally).  
- **`static/style.css`** → Custom CSS for styling beyond Bootstrap defaults.  
- **Templates (`/templates/`)**:  
  - `layout.html` → Base template with navbar and layout.  
  - `index.html` → Landing page for unauthenticated users.  
  - `login.html` → Login form.  
  - `register.html` → Registration form.  
  - `tasks.html` → Task list page with summary stats.  
  - `add_task.html` → Form for adding tasks.  
  - `edit_task.html` → Form for editing tasks.  
  - `analytics.html` → Dashboard with all charts and AI insights.  

---

## 🛠️ Installation & Usage  

1. Clone the repository or copy the project folder.  
2. Create a virtual environment (recommended):  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:  
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:  
   ```bash
   flask --app project run
   ```
5. Open in browser at: `http://127.0.0.1:5000/`  

---

## 💡 Design Choices  

- **Flask + SQLite**: Lightweight and beginner-friendly. SQLite is perfect for CS50 projects since it requires no external server.  
- **Chart.js**: Chosen for simple but beautiful interactive charts.  
- **Bootstrap 5**: Ensures the UI looks professional without too much CSS work.  
- **AI module kept simple**: Instead of complex ML, I focused on a regression-based approach and error analysis. Enough to demonstrate learning without over-engineering.  
- **Separation of concerns**: AI logic is in `ai.py`, database in `instance/app.db`, UI in templates, and main routes in `project.py`.  

---

## 📊 Example Workflow  

1. User registers and logs in.  
2. Adds a task with estimated time.  
3. AI gives a suggestion: “💡 AI Suggestion: 45 mins.”  
4. User completes the task and enters actual time.  
5. Analytics dashboard shows:  
   - Distribution of completed vs pending tasks.  
   - Which categories take most time.  
   - How often the user under/over-estimates.  
   - AI vs User error comparison.  

---

## 🚀 Future Improvements  

- Smarter AI model (e.g., decision trees or neural networks).  
- Task reminders via email or notifications.  
- Team-based dashboards (multiple users sharing tasks).  
- Export reports (PDF/CSV).  
- Integration with Google Calendar.  

---

## 👤 Author  

**Kalyan Koushik**  
AI Enthusiast & Future ML Engineer  
📍 Hyderabad, India  
