# PhishAwarenessTraining

Interactive web-based phishing awareness and training platform for simulated employees.
CIS-271 Capstone project.

## Tech Stack
- **Frontend:** HTML, CSS, JavaScript (Jinja2 server-rendered templates)
- **Backend:** Python + Flask
- **Database:** SQLite (via Flask-SQLAlchemy)
- **Auth:** Flask-Login (session-based)

## Setup

```bash
# 1. Create a virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Seed the database (creates demo users after Phase 1)
python data/seed_users.py

# 5. Run the app
python run.py
```

Open your browser at `http://127.0.0.1:5000`
