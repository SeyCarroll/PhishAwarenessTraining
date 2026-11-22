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

# 4. Seed the database (fake users, training lessons, practice emails)
python data/seed_users.py
python data/seed_lessons.py
python data/seed_scenarios.py

# 5. Run the app
python run.py
```

Open your browser at `http://127.0.0.1:5000`

## Test Logins
All users and the company (Brightside Logistics) are fictional.

| Username | Password   | Role     |
|----------|------------|----------|
| admin    | Admin123!  | admin    |
| jsmith   | Password1! | employee |
| mgarcia  | Password1! | employee |
| dlee     | Password1! | employee |
| bwilson  | Password1! | employee |

## Features
- **Login system** - simulated employees log in with a username and password (passwords are stored as hashes)
- **Training modules** - 5 lessons on spotting phishing, with example emails and key takeaways; progress is saved per user
- **Practice inbox** - 6 simulated emails (4 phishing, 2 legitimate); users decide "Phishing" or "Legitimate" and get feedback with the red flags explained; score is based on each user's latest answer per email
- **Training completion** - training is complete when a user finishes all 5 modules, answers all 6 practice emails, and scores 80% or higher in the inbox; the dashboard shows what is left
- **Admin page** - the admin account can view every employee's modules, inbox score, and completion status (other users get a 403 Forbidden error)
