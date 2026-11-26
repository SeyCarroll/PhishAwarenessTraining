from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app import db, login_manager


# plain UTC, no tzinfo, so sqlite keeps one consistent format
def utcnow():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50))
    role = db.Column(db.String(20), default="employee")

    training_required = db.Column(db.Boolean, default=False)

    created_at = db.Column(db.DateTime, default=utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_admin(self):
        return self.role == "admin"

    def __repr__(self):
        return f"<User {self.username}>"


class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    lesson_order = db.Column(db.Integer, nullable=False)
    content = db.Column(db.Text, nullable=False)


class LessonProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lesson.id"), nullable=False)
    completed_at = db.Column(db.DateTime, default=utcnow)


class Scenario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender_name = db.Column(db.String(100), nullable=False)
    sender_email = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text, nullable=False)
    is_phishing = db.Column(db.Boolean, nullable=False)
    # one string with | between the flags, split again in routes.get_flags
    red_flags = db.Column(db.Text)
    explanation = db.Column(db.Text)


class Attempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    scenario_id = db.Column(db.Integer, db.ForeignKey("scenario.id"), nullable=False)
    user_said_phishing = db.Column(db.Boolean, nullable=False)
    was_correct = db.Column(db.Boolean, nullable=False)
    attempted_at = db.Column(db.DateTime, default=utcnow)


class InboxEmail(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    scenario_id = db.Column(db.Integer, db.ForeignKey("scenario.id"), nullable=False)
    position = db.Column(db.Integer, nullable=False)


# flask-login calls this on every request to load the logged in user
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
