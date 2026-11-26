import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app, db
from app.models import User, LessonProgress, Attempt, InboxEmail

fake_users = [
    {
        "username": "admin",
        "password": "Admin123!",
        "full_name": "Alex Morgan",
        "department": "IT",
        "role": "admin",
        "training_required": False,
    },
    {
        "username": "jsmith",
        "password": "Password1!",
        "full_name": "John Smith",
        "department": "Accounting",
        "role": "employee",
        "training_required": True,
    },
    {
        "username": "mgarcia",
        "password": "Password1!",
        "full_name": "Maria Garcia",
        "department": "Human Resources",
        "role": "employee",
        "training_required": True,
    },
    {
        "username": "dlee",
        "password": "Password1!",
        "full_name": "David Lee",
        "department": "Shipping",
        "role": "employee",
        "training_required": False,
    },
    {
        "username": "bwilson",
        "password": "Password1!",
        "full_name": "Barbara Wilson",
        "department": "Customer Service",
        "role": "employee",
        "training_required": True,
    },
]


def seed():
    app = create_app()

    with app.app_context():
        LessonProgress.query.delete()
        Attempt.query.delete()
        InboxEmail.query.delete()
        User.query.delete()

        for info in fake_users:
            user = User(
                username=info["username"],
                full_name=info["full_name"],
                department=info["department"],
                role=info["role"],
                training_required=info["training_required"],
            )
            user.set_password(info["password"])
            db.session.add(user)

        db.session.commit()
        print(f"Added {len(fake_users)} users to the database.")

        print("\nTest logins:")
        for info in fake_users:
            print(f"  {info['username']:10} / {info['password']}")


if __name__ == "__main__":
    seed()
