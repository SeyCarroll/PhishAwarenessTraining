from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager


# ---------------------------------------------------------
# User table - stores the simulated employees and admins
# ---------------------------------------------------------
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50))
    role = db.Column(db.String(20), default="employee")  # "employee" or "admin"

    # True means this employee failed the simulated phishing test
    # and has to complete the training
    training_required = db.Column(db.Boolean, default=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Never store the real password, only a hashed version of it
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_admin(self):
        return self.role == "admin"

    def __repr__(self):
        return f"<User {self.username}>"


# Flask-Login uses this to get the user that is currently logged in
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ---------------------------------------------------------
# Lesson table - the training modules (used in Phase 2)
# ---------------------------------------------------------
class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    lesson_order = db.Column(db.Integer, nullable=False)  # what order to show lessons in
    content = db.Column(db.Text, nullable=False)


# Keeps track of which lessons each user has finished
class LessonProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lesson.id"), nullable=False)
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)


# ---------------------------------------------------------
# Scenario table - the fake emails for the inbox (used in Phase 3)
# ---------------------------------------------------------
class Scenario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender_name = db.Column(db.String(100), nullable=False)
    sender_email = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text, nullable=False)
    is_phishing = db.Column(db.Boolean, nullable=False)
    # Red flags are saved as one string separated by "|"
    # example: "Misspelled domain|Urgent language|Asks for password"
    red_flags = db.Column(db.Text)
    explanation = db.Column(db.Text)


# Saves each answer a user gives on a scenario
class Attempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    scenario_id = db.Column(db.Integer, db.ForeignKey("scenario.id"), nullable=False)
    user_said_phishing = db.Column(db.Boolean, nullable=False)
    was_correct = db.Column(db.Boolean, nullable=False)
    attempted_at = db.Column(db.DateTime, default=datetime.utcnow)


# ---------------------------------------------------------
# QuizResult table - final quiz scores (used in Phase 4)
# ---------------------------------------------------------
class QuizResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    score = db.Column(db.Integer, nullable=False)  # percent, 0-100
    passed = db.Column(db.Boolean, nullable=False)
    taken_at = db.Column(db.DateTime, default=datetime.utcnow)
