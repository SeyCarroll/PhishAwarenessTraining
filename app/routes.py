import random
from flask import Blueprint, render_template, redirect, url_for, request, flash, abort
from flask_login import login_user, logout_user, login_required, current_user
from flask_wtf.csrf import CSRFError
from app import db
from app.models import User, Lesson, LessonProgress, Scenario, Attempt, InboxEmail

main = Blueprint("main", __name__)

PASSING_SCORE = 80  # percent needed to pass the inbox
INBOX_SIZE = 8      # emails per round


@main.app_errorhandler(404)
def page_not_found(error):
    return render_template(
        "error.html",
        code=404,
        title="Page Not Found",
        message="Sorry, we couldn't find the page you were looking for. "
                "The link may be wrong or the page may have been removed.",
    ), 404


@main.app_errorhandler(403)
def forbidden(error):
    return render_template(
        "error.html",
        code=403,
        title="Access Denied",
        message="You don't have permission to view this page. "
                "If you think this is a mistake, contact the IT department at extension 4357.",
    ), 403


@main.app_errorhandler(CSRFError)
def csrf_error(error):
    return render_template(
        "error.html",
        code=400,
        title="Form Expired",
        message="This form has expired or could not be verified. "
                "Please go back, refresh the page, and try again.",
    ), 400


@main.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return redirect(url_for("main.login"))


@main.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Please enter both a username and password.", "error")
            return render_template("login.html")

        user = User.query.filter_by(username=username).first()

        if user is None or not user.check_password(password):
            flash("Invalid username or password.", "error")
            return render_template("login.html")

        login_user(user)
        flash(f"Welcome, {user.full_name}!", "success")
        return redirect(url_for("main.dashboard"))

    return render_template("login.html")


@main.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for("main.login"))


@main.route("/dashboard")
@login_required
def dashboard():
    progress = get_progress(current_user)
    return render_template("dashboard.html", progress=progress, passing_score=PASSING_SCORE)


def get_progress(user):
    lessons_done = len(get_completed_lesson_ids(user))
    lessons_total = Lesson.query.count()

    latest_attempts = get_latest_attempts(user)
    emails_answered = len(latest_attempts)
    emails_total = get_inbox_size()
    emails_correct = count_correct(latest_attempts)
    inbox_score = calculate_score(emails_correct, emails_total)

    all_lessons_done = lessons_total > 0 and lessons_done == lessons_total
    all_emails_answered = emails_total > 0 and emails_answered == emails_total
    passed_inbox = inbox_score >= PASSING_SCORE

    training_complete = all_lessons_done and all_emails_answered and passed_inbox

    return {
        "lessons_done": lessons_done,
        "lessons_total": lessons_total,
        "emails_answered": emails_answered,
        "emails_total": emails_total,
        "emails_correct": emails_correct,
        "inbox_score": inbox_score,
        "all_lessons_done": all_lessons_done,
        "all_emails_answered": all_emails_answered,
        "passed_inbox": passed_inbox,
        "training_complete": training_complete,
    }


@main.route("/admin")
@login_required
def admin():
    if not current_user.is_admin():
        abort(403)

    employees = User.query.filter_by(role="employee").order_by(User.full_name).all()

    rows = []
    required_count = 0
    required_complete_count = 0

    for employee in employees:
        progress = get_progress(employee)
        rows.append({"employee": employee, "progress": progress})

        if employee.training_required:
            required_count += 1
            if progress["training_complete"]:
                required_complete_count += 1

    return render_template(
        "admin.html",
        rows=rows,
        employee_count=len(employees),
        required_count=required_count,
        required_complete_count=required_complete_count,
        passing_score=PASSING_SCORE,
    )


@main.route("/admin/toggle/<int:user_id>", methods=["POST"])
@login_required
def toggle_training(user_id):
    if not current_user.is_admin():
        abort(403)

    employee = db.session.get(User, user_id)
    if employee is None or employee.is_admin():
        abort(404)

    employee.training_required = not employee.training_required
    db.session.commit()

    if employee.training_required:
        flash(f"{employee.full_name} is now required to complete training.", "success")
    else:
        flash(f"{employee.full_name} is no longer required to complete training.", "success")

    return redirect(url_for("main.admin"))


def get_completed_lesson_ids(user):
    rows = LessonProgress.query.filter_by(user_id=user.id).all()
    return [row.lesson_id for row in rows]


@main.route("/lessons")
@login_required
def lessons():
    all_lessons = Lesson.query.order_by(Lesson.lesson_order).all()
    completed_ids = get_completed_lesson_ids(current_user)

    return render_template(
        "lessons.html",
        lessons=all_lessons,
        completed_ids=completed_ids,
        lessons_done=len(completed_ids),
        lessons_total=len(all_lessons),
    )


@main.route("/lessons/<int:lesson_id>")
@login_required
def lesson(lesson_id):
    current_lesson = db.session.get(Lesson, lesson_id)

    if current_lesson is None:
        abort(404)

    all_lessons = Lesson.query.order_by(Lesson.lesson_order).all()
    previous_lesson = None
    next_lesson = None

    for i, lesson in enumerate(all_lessons):
        if lesson.id == current_lesson.id:
            if i > 0:
                previous_lesson = all_lessons[i - 1]
            if i < len(all_lessons) - 1:
                next_lesson = all_lessons[i + 1]
            break

    is_completed = current_lesson.id in get_completed_lesson_ids(current_user)

    return render_template(
        "lesson.html",
        lesson=current_lesson,
        previous_lesson=previous_lesson,
        next_lesson=next_lesson,
        is_completed=is_completed,
    )


@main.route("/lessons/<int:lesson_id>/complete", methods=["POST"])
@login_required
def complete_lesson(lesson_id):
    current_lesson = db.session.get(Lesson, lesson_id)
    if current_lesson is None:
        abort(404)

    already_done = LessonProgress.query.filter_by(
        user_id=current_user.id, lesson_id=current_lesson.id
    ).first()

    if already_done is None:
        progress = LessonProgress(user_id=current_user.id, lesson_id=current_lesson.id)
        db.session.add(progress)
        db.session.commit()
        flash(f"Nice work! You completed \"{current_lesson.title}\".", "success")
    else:
        flash("You already completed this lesson.", "success")

    next_lesson = Lesson.query.filter(Lesson.lesson_order > current_lesson.lesson_order) \
        .order_by(Lesson.lesson_order).first()

    if next_lesson is not None:
        return redirect(url_for("main.lesson", lesson_id=next_lesson.id))
    return redirect(url_for("main.lessons"))


# retries overwrite old answers, so only the last attempt per email counts
def get_latest_attempts(user):
    attempts = Attempt.query.filter_by(user_id=user.id).order_by(Attempt.attempted_at, Attempt.id).all()
    return {attempt.scenario_id: attempt for attempt in attempts}


def count_correct(latest_attempts):
    return sum(1 for attempt in latest_attempts.values() if attempt.was_correct)


def calculate_score(correct, total):
    if total == 0:
        return 0
    return round(correct / total * 100)


def get_inbox_size():
    return min(INBOX_SIZE, Scenario.query.count())


# clears past answers and deals a fresh random set of emails
def make_new_inbox(user):
    Attempt.query.filter_by(user_id=user.id).delete()
    InboxEmail.query.filter_by(user_id=user.id).delete()

    all_scenarios = Scenario.query.all()
    picked = random.sample(all_scenarios, get_inbox_size())

    for position, scenario in enumerate(picked, start=1):
        db.session.add(InboxEmail(user_id=user.id, scenario_id=scenario.id, position=position))

    db.session.commit()


def get_inbox_scenarios(user):
    rows = InboxEmail.query.filter_by(user_id=user.id).order_by(InboxEmail.position).all()

    # first visit: nothing stored yet, so build the inbox
    if not rows:
        make_new_inbox(user)
        rows = InboxEmail.query.filter_by(user_id=user.id).order_by(InboxEmail.position).all()

    scenarios = [db.session.get(Scenario, row.scenario_id) for row in rows]
    return [scenario for scenario in scenarios if scenario is not None]


# red_flags is stored in one string, items separated by |
def get_flags(scenario):
    return scenario.red_flags.split("|") if scenario.red_flags else []


def get_next_unanswered(user):
    latest_attempts = get_latest_attempts(user)
    for scenario in get_inbox_scenarios(user):
        if scenario.id not in latest_attempts:
            return scenario
    return None


@main.route("/inbox")
@login_required
def inbox():
    inbox_scenarios = get_inbox_scenarios(current_user)
    latest_attempts = get_latest_attempts(current_user)
    emails_correct = count_correct(latest_attempts)

    return render_template(
        "inbox.html",
        scenarios=inbox_scenarios,
        latest_attempts=latest_attempts,
        emails_answered=len(latest_attempts),
        emails_correct=emails_correct,
        emails_total=len(inbox_scenarios),
        inbox_score=calculate_score(emails_correct, len(inbox_scenarios)),
    )


@main.route("/inbox/retry", methods=["POST"])
@login_required
def retry_inbox():
    make_new_inbox(current_user)
    flash("Your inbox has been reset with a new set of emails. Good luck!", "success")
    return redirect(url_for("main.inbox"))


@main.route("/inbox/<int:scenario_id>")
@login_required
def email(scenario_id):
    scenario = db.session.get(Scenario, scenario_id)
    if scenario is None or scenario not in get_inbox_scenarios(current_user):
        abort(404)

    attempt = get_latest_attempts(current_user).get(scenario.id)
    if attempt is not None:
        return render_template(
            "result.html",
            scenario=scenario,
            was_correct=attempt.was_correct,
            user_said_phishing=attempt.user_said_phishing,
            flags=get_flags(scenario),
            next_scenario=get_next_unanswered(current_user),
            already_answered=True,
        )

    return render_template("email.html", scenario=scenario)


@main.route("/inbox/<int:scenario_id>/answer", methods=["POST"])
@login_required
def answer_email(scenario_id):
    scenario = db.session.get(Scenario, scenario_id)
    if scenario is None or scenario not in get_inbox_scenarios(current_user):
        abort(404)

    if scenario.id in get_latest_attempts(current_user):
        flash("You already answered this email. Use Retry All to start over with new emails.", "error")
        return redirect(url_for("main.email", scenario_id=scenario.id))

    answer = request.form.get("answer")
    if answer not in ("phishing", "legitimate"):
        flash("Please choose Phishing or Legitimate.", "error")
        return redirect(url_for("main.email", scenario_id=scenario.id))

    user_said_phishing = answer == "phishing"
    was_correct = user_said_phishing == scenario.is_phishing

    attempt = Attempt(
        user_id=current_user.id,
        scenario_id=scenario.id,
        user_said_phishing=user_said_phishing,
        was_correct=was_correct,
    )
    db.session.add(attempt)
    db.session.commit()

    return render_template(
        "result.html",
        scenario=scenario,
        was_correct=was_correct,
        user_said_phishing=user_said_phishing,
        flags=get_flags(scenario),
        next_scenario=get_next_unanswered(current_user),
        already_answered=False,
    )
