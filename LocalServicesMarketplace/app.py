from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from decimal import Decimal, InvalidOperation
import os

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "change-this-secret-key")

DB_CONFIG = {
    "host": os.environ.get("MYSQL_HOST", "localhost"),
    "user": os.environ.get("MYSQL_USER", "root"),
    "password": os.environ.get("MYSQL_PASSWORD", "MySQL@12345"),
    "database": os.environ.get("MYSQL_DATABASE", "local_services"),
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

def valid_money(value):
    try:
        number = Decimal(value)
        return number if number >= 0 else None
    except (InvalidOperation, ValueError, TypeError):
        return None

@app.route("/")
def home():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM freelancers ORDER BY created_at DESC LIMIT 6")
    freelancers = cursor.fetchall()
    cursor.execute("SELECT * FROM requests ORDER BY created_at DESC LIMIT 6")
    requests_list = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template("index.html", freelancers=freelancers, requests=requests_list)

@app.route("/freelancers")
def freelancers():
    city = request.args.get("city", "").strip()
    skill = request.args.get("skill", "").strip()
    min_rate = request.args.get("min_rate", "").strip()
    max_rate = request.args.get("max_rate", "").strip()

    conditions, params = [], []
    if city:
        conditions.append("city LIKE %s")
        params.append(f"%{city}%")
    if skill:
        conditions.append("skills LIKE %s")
        params.append(f"%{skill}%")
    if valid_money(min_rate) is not None:
        conditions.append("hourly_rate >= %s")
        params.append(min_rate)
    if valid_money(max_rate) is not None:
        conditions.append("hourly_rate <= %s")
        params.append(max_rate)

    sql = "SELECT * FROM freelancers"
    if conditions:
        sql += " WHERE " + " AND ".join(conditions)
    sql += " ORDER BY created_at DESC"

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(sql, tuple(params))
    rows = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template(
        "freelancers.html",
        freelancers=rows,
        city=city,
        skill=skill,
        min_rate=min_rate,
        max_rate=max_rate,
    )

@app.route("/freelancer/<int:freelancer_id>")
def freelancer_detail(freelancer_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM freelancers WHERE id=%s", (freelancer_id,))
    freelancer = cursor.fetchone()
    cursor.close()
    db.close()

    if not freelancer:
        flash("Freelancer not found.", "error")
        return redirect(url_for("freelancers"))

    return render_template("freelancer_detail.html", freelancer=freelancer)

@app.route("/requests")
def client_requests():
    city = request.args.get("city", "").strip()
    keyword = request.args.get("keyword", "").strip()
    min_budget = request.args.get("min_budget", "").strip()
    max_budget = request.args.get("max_budget", "").strip()

    conditions, params = [], []
    if city:
        conditions.append("city LIKE %s")
        params.append(f"%{city}%")
    if keyword:
        conditions.append("(title LIKE %s OR task_description LIKE %s)")
        params.extend([f"%{keyword}%", f"%{keyword}%"])
    if valid_money(min_budget) is not None:
        conditions.append("budget >= %s")
        params.append(min_budget)
    if valid_money(max_budget) is not None:
        conditions.append("budget <= %s")
        params.append(max_budget)

    sql = "SELECT * FROM requests"
    if conditions:
        sql += " WHERE " + " AND ".join(conditions)
    sql += " ORDER BY created_at DESC"

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(sql, tuple(params))
    rows = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template(
        "requests.html",
        requests=rows,
        city=city,
        keyword=keyword,
        min_budget=min_budget,
        max_budget=max_budget,
    )

@app.route("/request/<int:request_id>")
def request_detail(request_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM requests WHERE id=%s", (request_id,))
    client_request = cursor.fetchone()
    cursor.close()
    db.close()

    if not client_request:
        flash("Request not found.", "error")
        return redirect(url_for("client_requests"))

    return render_template("request_detail.html", request=client_request)

@app.route("/join", methods=["GET", "POST"])
def join_as_freelancer():
    if request.method == "POST":
        data = {key: request.form.get(key, "").strip() for key in
                ["name", "skills", "city", "hourly_rate", "bio", "email", "phone"]}

        if not all(data.values()):
            flash("Please complete every field.", "error")
            return render_template("join.html")

        rate = valid_money(data["hourly_rate"])
        if rate is None:
            flash("Enter a valid hourly rate.", "error")
            return render_template("join.html")

        db = get_db()
        cursor = db.cursor()
        try:
            cursor.execute("""
                INSERT INTO freelancers
                (name, skills, city, hourly_rate, bio, email, phone, image)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                data["name"], data["skills"], data["city"], rate,
                data["bio"], data["email"], data["phone"],
                "freelancer-default.jpg"  # Default image
            ))
            db.commit()
            flash("Your freelancer profile is live!", "success")
            return redirect(url_for("freelancers"))
        except Error:
            db.rollback()
            flash("Could not create the profile. Please try again.", "error")
            return render_template("join.html")
        finally:
            cursor.close()
            db.close()

    return render_template("join.html")

@app.route("/post-request", methods=["GET", "POST"])
def post_request():
    if request.method == "POST":
        data = {key: request.form.get(key, "").strip() for key in
                ["title", "task_description", "budget", "city", "contact_email", "contact_phone"]}

        if not all(data.values()):
            flash("Please complete every field.", "error")
            return render_template("post_request.html")

        budget = valid_money(data["budget"])
        if budget is None:
            flash("Enter a valid budget.", "error")
            return render_template("post_request.html")

        db = get_db()
        cursor = db.cursor()
        try:
            cursor.execute("""
                INSERT INTO requests
                (title, task_description, budget, city, contact_email, contact_phone)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, (
                data["title"], data["task_description"], budget,
                data["city"], data["contact_email"], data["contact_phone"]
            ))
            db.commit()
            flash("Your request has been posted!", "success")
            return redirect(url_for("client_requests"))
        except Error:
            db.rollback()
            flash("Could not post the request. Please try again.", "error")
            return render_template("post_request.html")
        finally:
            cursor.close()
            db.close()

    return render_template("post_request.html")

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
