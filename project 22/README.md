Job Portal Management System
1. Introduction

The Job Portal Management System is a web-based application developed using Python, Flask, HTML, CSS, and SQLite.

The main purpose of this project is to provide a platform where job seekers can search and apply for jobs, while employers can post job vacancies and view applications.

2. Objectives
Provide online job searching facilities.
Allow job seekers to register and apply for jobs.
Allow employers to post job vacancies.
Store user, job, and application information in a database.
Provide a simple and user-friendly interface.
Test the major functions using automated test cases.
3. Technologies Used
Python 3
Flask
SQLite
HTML5
CSS3
Jinja2
Pytest
4. Features
Job Seeker
Register account
Login
View available jobs
Search jobs
Apply for jobs
View submitted applications
Employer
Register account
Login
Post new jobs
View posted jobs
View applicants
5. System Architecture
              ┌──────────────────┐
              │      User        │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │  Flask Web App   │
              └────────┬─────────┘
                       │
             ┌─────────┴─────────┐
             ▼                   ▼
      ┌──────────────┐    ┌──────────────┐
      │ Job Seeker   │    │   Employer   │
      └──────┬───────┘    └──────┬───────┘
             │                   │
             └─────────┬─────────┘
                       ▼
                ┌─────────────┐
                │   SQLite    │
                │   Database  │
                └─────────────┘

6. Database Tables
Users
Field	Description
id	User ID
username	Username
password	Password
role	seeker/employer
Jobs
Field	Description
id	Job ID
title	Job title
company	Company name
location	Job location
description	Job description
employer_id	Employer ID
Applications
Field	Description
id	Application ID
job_id	Applied job
applicant_id	Applicant
resume	Resume information
7. Installation

Install Python 3 and open a terminal in the project directory.

Install dependencies:

pip install -r requirements.txt


Run the application:

python app.py


Open the browser and visit:

http://127.0.0.1:5000

8. Testing

Run the automated testbench:

pytest -v


The testbench verifies:

Home page
User registration
User login
Job posting
Job searching
Job application
Duplicate application prevention
9. Simulation

Run:

python simulation/simulation.py


The simulation demonstrates the complete workflow:

Employer Registration
        ↓
Employer Login
        ↓
Post Job
        ↓
Job Seeker Registration
        ↓
Job Seeker Login
        ↓
Search Jobs
        ↓
Apply for Job
        ↓
Application Stored

10. Future Enhancements
Email notifications
Resume upload
Advanced job filtering
Admin dashboard
Password encryption
Company profiles
Job recommendation system
Online interview scheduling
11. Conclusion

The Job Portal Management System provides a simple platform for connecting employers and job seekers. The project demonstrates web development, database management, authentication, job management, application processing, testing, and simulation using Python and Flask.