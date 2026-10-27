import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# These are created here so other files (models.py, routes.py) can import them
db = SQLAlchemy()
login_manager = LoginManager()

# Get the folder this project is in so the database path works on any computer
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def create_app():
    app = Flask(__name__)

    # Secret key is used by Flask to keep login sessions secure.
    # It reads from an environment variable if one is set, otherwise uses a dev key.
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    # SQLite database file is saved in the data folder
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(BASE_DIR, "data", "phish_training.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    login_manager.init_app(app)
    # If someone tries to visit a page that needs login, send them here
    login_manager.login_view = "main.login"
    login_manager.login_message = "Please log in to access that page."

    # Import routes here (not at the top) to avoid a circular import
    from app.routes import main
    app.register_blueprint(main)

    # Create the database tables if they don't exist yet
    with app.app_context():
        from app import models
        db.create_all()

    return app
