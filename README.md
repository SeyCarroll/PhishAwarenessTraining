# PhishAwarenessTraining

Interactive web-based phishing awareness and training platform for simulated employees.
CIS-271 Capstone project.

## Tech Stack
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python + Flask
- **Database:** SQLite
- **Auth:** Flask-Login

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

# 4. Seed the database (fake users, training lessons, practice emails)
python data/seed_all.py

# 5. Run the app
python run.py
```

Open your browser at `http://127.0.0.1:5000`

Running `python data/seed_all.py` again resets all users, progress, and answers back to the starting data.

To add new practice emails or lessons, add a new entry to the list in `data/seed_scenarios.py` or `data/seed_lessons.py`, then run `python data/seed_all.py`.

## Test Logins
All users and the company (Phish Awareness) are fictional.

| Username | Password   | Role     | Training Required |
|----------|------------|----------|-------------------|
| admin    | Admin123!  | admin    | No                |
| jsmith   | Password1! | employee | Yes               |
| mgarcia  | Password1! | employee | Yes               |
| dlee     | Password1! | employee | No                |
| bwilson  | Password1! | employee | Yes               |
