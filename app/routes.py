from flask import Blueprint, render_template, redirect, url_for, request, flash, abort
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User, Lesson, LessonProgress

main = Blueprint("main", __name__)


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
    lessons_done = len(get_completed_lesson_ids(current_user))
    lessons_total = Lesson.query.count()

    return render_template(
        "dashboard.html",
        lessons_done=lessons_done,
        lessons_total=lessons_total,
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
