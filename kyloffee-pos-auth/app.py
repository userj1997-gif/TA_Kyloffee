import os
import sqlite3
from functools import wraps
from pathlib import Path

from flask import (
    Flask,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"
STAFF_INVITATION_CODE = "KYLOFFEE-STAFF"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "dev-secret-key-change-this-before-production",
)


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DATABASE)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.commit()
    db.close()


def login_required(view_func):
    @wraps(view_func)
    def wrapped_view(**kwargs):
        if not session.get("user_id"):
            flash("Silakan login terlebih dahulu.", "error")
            return redirect(url_for("login"))
        return view_func(**kwargs)

    return wrapped_view


def get_user_by_email(email):
    return get_db().execute(
        "SELECT * FROM users WHERE email = ?",
        (email.strip().lower(),),
    ).fetchone()


def validate_auth_fields(full_name=None, email=None, password=None):
    errors = []
    if full_name is not None and not full_name.strip():
        errors.append("Nama lengkap wajib diisi.")
    if not email or not email.strip():
        errors.append("Email wajib diisi.")
    elif "@" not in email or "." not in email.split("@")[-1]:
        errors.append("Format email tidak valid.")
    if not password:
        errors.append("Password wajib diisi.")
    elif len(password) < 6:
        errors.append("Password minimal 6 karakter.")
    return errors


@app.route("/")
def opening():
    return render_template("opening.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        errors = validate_auth_fields(email=email, password=password)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("login.html", email=email)

        user = get_user_by_email(email)
        if user is None or not check_password_hash(user["password_hash"], password):
            flash("Email atau password salah.", "error")
            return render_template("login.html", email=email)

        session.clear()
        session["user_id"] = user["id"]
        session["full_name"] = user["full_name"]
        session["role"] = user["role"]
        flash("Login berhasil.", "success")
        return redirect(url_for("dashboard"))

    return render_template("login.html")


def register_user(role):
    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    errors = validate_auth_fields(full_name=full_name, email=email, password=password)
    if role == "staff":
        invitation_code = request.form.get("invitation_code", "").strip()
        if invitation_code != STAFF_INVITATION_CODE:
            errors.append("Kode undangan tidak valid.")

    if errors:
        for error in errors:
            flash(error, "error")
        template_name = "register_owner.html" if role == "owner" else "register_staff.html"
        return render_template(
            template_name,
            full_name=full_name,
            email=email,
        )

    password_hash = generate_password_hash(password)
    db = get_db()
    try:
        db.execute(
            """
            INSERT INTO users (full_name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (full_name, email, password_hash, role),
        )
        db.commit()
    except sqlite3.IntegrityError:
        flash("Email sudah terdaftar. Silakan gunakan email lain atau login.", "error")
        template_name = "register_owner.html" if role == "owner" else "register_staff.html"
        return render_template(
            template_name,
            full_name=full_name,
            email=email,
        )

    role_label = "Owner" if role == "owner" else "Staff"
    flash(f"Registrasi {role_label} berhasil, silakan login.", "success")
    return redirect(url_for("login"))


@app.route("/register/owner", methods=["GET", "POST"])
def register_owner():
    if request.method == "POST":
        return register_user("owner")
    return render_template("register_owner.html")


@app.route("/register/staff", methods=["GET", "POST"])
def register_staff():
    if request.method == "POST":
        return register_user("staff")
    return render_template("register_staff.html")


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template(
        "dashboard_placeholder.html",
        full_name=session.get("full_name", "User"),
        role=session.get("role", "user").capitalize(),
    )


@app.route("/logout")
def logout():
    session.clear()
    flash("Anda sudah logout.", "success")
    return redirect(url_for("login"))


init_db()

if __name__ == "__main__":
    app.run(debug=True)
