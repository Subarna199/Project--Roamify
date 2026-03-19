# Roamify 🌍 — Smart Trip Cost Planner (Flask Version)

Full auto-sync between database and web app using Flask + SQLite.

---

## Project Structure

```
roamify/
├── app.py                 ← Flask server — run this to start the app
├── setup_db.py            ← Run once to create the database
├── destinations.csv       ← Edit to add cities, then re-run setup_db.py
├── roamify.db             ← SQLite database (auto-created)
└── templates/
    └── index.html         ← Web app (do NOT open directly — use the server)
```

---

## Setup (One Time Only)

### 1. Install Python
Download from https://python.org/downloads
⚠️ Check "Add Python to PATH" during install

### 2. Install Flask
Open terminal in VS Code and run:
```bash
pip install flask
```

### 3. Create the Database
```bash
python setup_db.py
```

---

## Running the App (Every Time)

```bash
python app.py
```

Then open your browser at:
```
http://127.0.0.1:5000
```

---

## Adding a New City

### Option A — Via the Web App (Easiest)
1. Run the app: `python app.py`
2. Open browser at http://127.0.0.1:5000
3. Scroll to "Add New City" section
4. Fill in the form and click Save
5. City appears instantly everywhere ✅

### Option B — Via CSV
1. Add a row to `destinations.csv`
2. Run `python setup_db.py`
3. Restart the app: `python app.py`

---

## Stopping the Server
Press `Ctrl + C` in the terminal.
