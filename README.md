# 📚 Student Assignment & Deadline Tracker

A colorful, responsive web app built with **Python Flask + SQLite** to help students manage assignments, deadlines, and priorities — all stored locally with no login required.

---

## ✨ Features

| Feature | Detail |
|---|---|
| **Add / Edit / Delete** | Full CRUD for assignments |
| **Mark Complete** | One-click toggle with visual strikethrough |
| **Subject Categories** | Filter by subject (Math, Science, etc.) |
| **Priority Levels** | Low / Medium / High colour-coded badges |
| **Overdue Detection** | Automatic visual flag for missed deadlines |
| **Stats Dashboard** | Live counts for Total / Pending / Overdue / Completed |
| **Sort & Filter** | By due date, priority, subject, or title |
| **Persistent Storage** | SQLite database (`assignments.db`) saved locally |
| **Responsive UI** | Works on desktop, tablet, and mobile |

---

## 🚀 How to Run (Step-by-Step)

### Prerequisites
- Python **3.8 or higher** installed on your computer  
  Check with: `python --version`

---

### Step 1 — Clone or download this project

Place the project folder anywhere you like, e.g. `C:\projects\student-assignment-tracker`.

---

### Step 2 — Open a terminal in the project folder

**Windows:**
```
Win + R → type cmd → cd C:\path\to\student-assignment-tracker
```
Or right-click the folder → "Open in Terminal".

**Mac / Linux:**
```bash
cd /path/to/student-assignment-tracker
```

---

### Step 3 — (Recommended) Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` appear at the start of your terminal prompt.

---

### Step 4 — Install dependencies

```bash
pip install -r requirements.txt
```

This installs **Flask** (the only dependency).

---

### Step 5 — Run the app

```bash
python app.py
```

You will see:

```
✅  Student Assignment Tracker is running!
📚  Open your browser and go to: http://127.0.0.1:5000
```

---

### Step 6 — Open in your browser

Go to: **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

That's it! The SQLite database (`assignments.db`) is created automatically on first run.

---

## 📂 Project Structure

```
student-assignment-tracker/
│
├── app.py                  ← Flask application & all routes
├── assignments.db          ← SQLite database (auto-created on first run)
├── requirements.txt        ← Python dependencies
│
├── templates/
│   ├── index.html          ← Dashboard / assignment list
│   └── add_edit.html       ← Add / Edit assignment form
│
└── static/
    ├── style.css           ← All styles (responsive, colorful)
    └── main.js             ← Client-side enhancements
```

---

## 🎨 Screenshots (what to expect)

- **Dashboard** — coloured stat cards (Total / Pending / Overdue / Completed), filter bar, assignment cards with priority badges
- **Overdue** — assignments past due date have a red left border and an "Overdue" badge
- **Completed** — greyed-out cards with strikethrough title and green check
- **Add/Edit form** — subject autocomplete, date picker, priority radio buttons

---

## 🛑 To stop the server

Press `Ctrl + C` in the terminal.

---

## 🔄 Resetting the database

Delete `assignments.db` in the project root and restart `python app.py` — a fresh empty database will be created.

---

## 🧩 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3 + Flask |
| Database | SQLite (via Python `sqlite3` stdlib) |
| Frontend | HTML5, CSS3 (custom), Vanilla JavaScript |
| Templating | Jinja2 (built into Flask) |
