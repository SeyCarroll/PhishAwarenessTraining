from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret-key-change-in-production"

    @app.route("/")
    def index():
        return "PhishAwarenessTraining is running."

    return app

