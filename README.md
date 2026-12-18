
# JobPortal – Job Application Management Platform

A full-stack job application management platform built with Python and Django. It provides separate workflows for job seekers and recruiters to manage job postings, applications, candidate reviews, interview scheduling and recruitment analytics.

## Features

### Authentication and User Management
- Candidate and recruiter registration
- Login and logout
- Role-based access control
- Custom Django user model

### Job Management
- Recruiter company management
- Create, edit and manage job postings
- Open and closed job status
- Job browsing and job details

### Application Management
- Candidate job applications
- Resume upload and validation
- Cover letter submission
- Application status tracking
- Application status history
- Private recruiter notes

### Interview Management
- Schedule interviews
- Reschedule interviews
- Complete or cancel interviews
- Candidate interview information

### Recruitment Analytics
- Recruiter dashboard
- Application statistics
- Application status distribution
- Monthly application trends
- Job performance information

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| Database | MySQL |
| Frontend | HTML, CSS, Bootstrap, JavaScript |
| API framework | Django REST Framework (installed; API implementation to be verified) |
| Data handling | Django ORM |
| Version control | Git and GitHub |

## Project Structure

```text
JobApplicationPlatform/
│
├── accounts/
├── analytics/
├── applications/
├── companies/
├── config/
├── interviews/
├── jobs/
├── resumes/
├── media/
├── static/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd JobApplicationPlatform
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update the values in `.env` with your local MySQL database credentials and a new Django secret key.

### 5. Create the MySQL database

```sql
CREATE DATABASE job_application_platform
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Create and configure a MySQL user with appropriate privileges for this database.

### 6. Run migrations

```bash
python manage.py migrate
```

### 7. Create an administrator

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Testing

Run automated tests:

```bash
python manage.py test
```

Check Django configuration:

```bash
python manage.py check
```

## Current Development Status

The project includes candidate and recruiter workflows, job management, application tracking, interview management and recruitment analytics.

AI-powered resume intelligence and advanced job matching are planned for future development.

## Security Notes

- Never commit `.env` or production secrets.
- Do not upload private candidate resumes to a public repository.
- Configure secure production settings before deployment.
- Use appropriate database permissions in production.

## Future Enhancements

- AI-powered resume parsing
- Automated skill extraction
- Resume-to-job matching
- Candidate recommendation and ranking
- Advanced recruitment analytics
- Production deployment

## Author

Pavan T S

B.E. – Artificial Intelligence and Machine Learning, 2026
