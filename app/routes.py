from flask import Blueprint, render_template, redirect, url_for, request, flash, abort
from flask_login import login_user, logout_user, login_required, current_user
from flask_wtf.csrf import CSRFError
from app import db
from app.models import User, Lesson, LessonProgress, Scenario, Attempt

main = Blueprint("main", __name__)

PASSING_SCORE = 80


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

        if username == "" or password == "":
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
    emails_total = Scenario.query.count()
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


def get_completed_lesson_ids(user):
    progress_rows = LessonProgress.query.filter_by(user_id=user.id).all()
    completed_ids = []
    for row in progress_rows:
        completed_ids.append(row.lesson_id)
    return completed_ids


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

    for i in range(len(all_lessons)):
        if all_lessons[i].id == current_lesson.id:
            if i > 0:
                previous_lesson = all_lessons[i - 1]
            if i < len(all_lessons) - 1:
                next_lesson = all_lessons[i + 1]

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


def get_latest_attempts(user):
    attempts = Attempt.query.filter_by(user_id=user.id).order_by(Attempt.attempted_at, Attempt.id).all()
    latest = {}
    for attempt in attempts:
        latest[attempt.scenario_id] = attempt
    return latest


def count_correct(latest_attempts):
    correct = 0
    for attempt in latest_attempts.values():
        if attempt.was_correct:
            correct += 1
    return correct


def calculate_score(correct, total):
    if total == 0:
        return 0
    return round(correct / total * 100)


@main.route("/inbox")
@login_required
def inbox():
    all_scenarios = Scenario.query.order_by(Scenario.id).all()
    latest_attempts = get_latest_attempts(current_user)
    emails_correct = count_correct(latest_attempts)

    return render_template(
        "inbox.html",
        scenarios=all_scenarios,
        latest_attempts=latest_attempts,
        emails_answered=len(latest_attempts),
        emails_correct=emails_correct,
        emails_total=len(all_scenarios),
        inbox_score=calculate_score(emails_correct, len(all_scenarios)),
    )


@main.route("/inbox/<int:scenario_id>")
@login_required
def email(scenario_id):
    scenario = db.session.get(Scenario, scenario_id)
    if scenario is None:
        abort(404)

    return render_template("email.html", scenario=scenario)


@main.route("/inbox/<int:scenario_id>/answer", methods=["POST"])
@login_required
def answer_email(scenario_id):
    scenario = db.session.get(Scenario, scenario_id)
    if scenario is None:
        abort(404)

    answer = request.form.get("answer")
    if answer != "phishing" and answer != "legitimate":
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

    flags = []
    if scenario.red_flags:
        flags = scenario.red_flags.split("|")

    next_scenario = Scenario.query.filter(Scenario.id > scenario.id).order_by(Scenario.id).first()

    return render_template(
        "result.html",
        scenario=scenario,
        was_correct=was_correct,
        user_said_phishing=user_said_phishing,
        flags=flags,
        next_scenario=next_scenario,
    )
