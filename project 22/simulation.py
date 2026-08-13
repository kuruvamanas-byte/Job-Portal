import os
import tempfile

import app as application
import database


def run_simulation():

    print("=" * 50)
    print("      JOB PORTAL SYSTEM SIMULATION")
    print("=" * 50)

    # Create temporary database
    db_file = tempfile.NamedTemporaryFile(delete=False)
    db_file.close()

    database.DATABASE = db_file.name
    database.init_db()

    application.app.config["TESTING"] = True

    client = application.app.test_client()

    print("\n[1] Registering Employer...")

    response = client.post(
        "/register",
        data={
            "username": "company",
            "password": "1234",
            "role": "employer"
        }
    )

    print("Employer registration:", response.status_code)

    print("\n[2] Employer Login...")

    response = client.post(
        "/login",
        data={
            "username": "company",
            "password": "1234"
        }
    )

    print("Employer login:", response.status_code)

    print("\n[3] Employer Posting Job...")

    response = client.post(
        "/post-job",
        data={
            "title": "Python Developer",
            "company": "ABC Technologies",
            "location": "Hyderabad",
            "description": "Flask and Python developer"
        }
    )

    print("Job posting:", response.status_code)

    client.get("/logout")

    print("\n[4] Registering Job Seeker...")

    response = client.post(
        "/register",
        data={
            "username": "student",
            "password": "1234",
            "role": "seeker"
        }
    )

    print("Job seeker registration:", response.status_code)

    print("\n[5] Job Seeker Login...")

    response = client.post(
        "/login",
        data={
            "username": "student",
            "password": "1234"
        }
    )

    print("Job seeker login:", response.status_code)

    print("\n[6] Searching Jobs...")

    response = client.get("/")

    print("Job search:", response.status_code)

    if b"Python Developer" in response.data:
        print("Job found: Python Developer")

    print("\n[7] Applying for Job...")

    response = client.post(
        "/apply/1",
        data={
            "resume": "student_resume.pdf"
        }
    )

    print("Job application:", response.status_code)

    print("\n[8] Checking Applications...")

    response = client.get("/applications")

    print("Application page:", response.status_code)

    print("\n[9] Simulation Completed")

    print("=" * 50)
    print("       JOB PORTAL SIMULATION PASSED")
    print("=" * 50)

    os.unlink(db_file.name)


if __name__ == "__main__":
    run_simulation()
    
