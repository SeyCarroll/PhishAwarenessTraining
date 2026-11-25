import seed_users
import seed_lessons
import seed_scenarios


if __name__ == "__main__":
    print("=== Seeding users ===")
    seed_users.seed()

    print("\n=== Seeding training modules ===")
    seed_lessons.seed()

    print("\n=== Seeding practice emails ===")
    seed_scenarios.seed()

    print("\nDone! Run the app with:  python run.py")
