from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import get_db, init_db

app = Flask(__name__)
app.secret_key = "job-portal-secret-key"

init_db()


@app.route("/")
def index():
    db = get_db()
    jobs = db.execute(
        "SELECT * FROM jobs ORDER BY id DESC"
    ).fetchall()
    db.close()

    return render_template("index.html", jobs=jobs)


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        role = request.form["role"]

        db = get_db()

        try:
            db.execute(
                "INSERT INTO users(username, password, role) VALUES (?, ?, ?)",
                (username, password, role)
            )

            db.commit()
            flash("Registration successful.")
            return redirect(url_for("login"))

        except Exception:
            flash("Username already exists.")

        finally:
            db.close()

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        db = get_db()

        user = db.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()

        db.close()

        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            flash("Login successful.")
            return redirect(url_for("index"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.")

    return redirect(url_for("index"))


@app.route("/post-job", methods=["GET", "POST"])
def post_job():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "employer":
        flash("Only employers can post jobs.")
        return redirect(url_for("index"))

    if request.method == "POST":

        title = request.form["title"]
        company = request.form["company"]
        location = request.form["location"]
        description = request.form["description"]

        db = get_db()

        db.execute("""
            INSERT INTO jobs
            (title, company, location, description, employer_id)
            VALUES (?, ?, ?, ?, ?)
        """, (
            title,
            company,
            location,
            description,
            session["user_id"]
        ))

        db.commit()
        db.close()

        flash("Job posted successfully.")

        return redirect(url_for("index"))

    return render_template("post_job.html")


@app.route("/apply/<int:job_id>", methods=["POST"])
def apply(job_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "seeker":
        flash("Only job seekers can apply.")
        return redirect(url_for("index"))

    resume = request.form.get("resume", "")

    db = get_db()

    try:

        db.execute("""
            INSERT INTO applications
            (job_id, applicant_id, resume)
            VALUES (?, ?, ?)
        """, (
            job_id,
            session["user_id"],
            resume
        ))

        db.commit()

        flash("Application submitted successfully.")

    except Exception:

        flash("You have already applied for this job.")

    finally:

        db.close()

    return redirect(url_for("index"))


@app.route("/applications")
def applications():

    if "user_id" not in session:
        return redirect(url_for("login"))

    db = get_db()

    if session["role"] == "employer":

        applications = db.execute("""
            SELECT
                applications.id,
                users.username,
                jobs.title,
                applications.resume
            FROM applications
            JOIN users
                ON applications.applicant_id = users.id
            JOIN jobs
                ON applications.job_id = jobs.id
            WHERE jobs.employer_id = ?
        """, (session["user_id"],)).fetchall()

    else:

        applications = db.execute("""
            SELECT
                applications.id,
                jobs.title,
                jobs.company,
                applications.resume
            FROM applications
            JOIN jobs
                ON applications.job_id = jobs.id
            WHERE applications.applicant_id = ?
        """, (session["user_id"],)).fetchall()

    db.close()

    return render_template(
        "applications.html",
        applications=applications
    )


if __name__ == "__main__":
    app.run(debug=True)
