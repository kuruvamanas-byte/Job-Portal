import os
import tempfile
import pytest

import app as application
import database


@pytest.fixture
def client():

    db_file = tempfile.NamedTemporaryFile(delete=False)
    db_file.close()

    database.DATABASE = db_file.name

    application.app.config["TESTING"] = True

    with application.app.test_client() as client:

        database.init_db()

        yield client

    os.unlink(db_file.name)


def test_home_page(client):

    response = client.get("/")

    assert response.status_code == 200
    assert b"Job Portal" in response.data


def test_register_user(client):

    response = client.post(
        "/register",
        data={
            "username": "john",
            "password": "1234",
            "role": "seeker"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Registration successful" in response.data


def test_login(client):

    client.post(
        "/register",
        data={
            "username": "john",
            "password": "1234",
            "role": "seeker"
        }
    )

    response = client.post(
        "/login",
        data={
            "username": "john",
            "password": "1234"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Login successful" in response.data


def test_invalid_login(client):

    response = client.post(
        "/login",
        data={
            "username": "wrong",
            "password": "wrong"
        },
        follow_redirects=True
    )

    assert b"Invalid username or password" in response.data


def test_employer_posts_job(client):

    client.post(
        "/register",
        data={
            "username": "company",
            "password": "1234",
            "role": "employer"
        }
    )

    client.post(
        "/login",
        data={
            "username": "company",
            "password": "1234"
        }
    )

    response = client.post(
        "/post-job",
        data={
            "title": "Python Developer",
            "company": "ABC Technologies",
            "location": "Hyderabad",
            "description": "Python Flask Developer"
        },
        follow_redirects=True
    )

    assert b"Job posted successfully" in response.data
    assert b"Python Developer" in response.data


def test_job_application(client):

    # Employer registration
    client.post(
        "/register",
        data={
            "username": "employer",
            "password": "1234",
            "role": "employer"
        }
    )

    client.post(
        "/login",
        data={
            "username": "employer",
            "password": "1234"
        }
    )

    # Post job
    client.post(
        "/post-job",
        data={
            "title": "Software Engineer",
            "company": "XYZ Ltd",
            "location": "Bangalore",
            "description": "Software development job"
        }
    )

    client.get("/logout")

    # Seeker registration
    client.post(
        "/register",
        data={
            "username": "student",
            "password": "1234",
            "role": "seeker"
        }
    )

    client.post(
        "/login",
        data={
            "username": "student",
            "password": "1234"
        }
    )

    # Apply for job
    response = client.post(
        "/apply/1",
        data={
            "resume": "resume.pdf"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Application submitted successfully" in response.data
