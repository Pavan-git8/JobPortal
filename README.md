# JobPortal – Full-Stack Job Application Platform

A full-stack web application built using **Python, Django, and MySQL** that connects job seekers with recruiters. Candidates can discover jobs, submit applications, upload resumes, and track application progress. Recruiters can manage job postings, review candidates, schedule interviews, and monitor recruitment performance.

## Key Features

### Candidate Module
- Candidate registration, login, and authentication.
- Browse and view available job openings.
- Apply for jobs with resume uploads (PDF, DOC, DOCX).
- Submit cover letters.
- Track application status and history.
- View scheduled interviews.
- Manage profile information and password.

### Recruiter Module
- Recruiter registration and authentication.
- Create and manage company profiles.
- Post, edit, close, reopen, and delete job listings.
- Review candidate applications and resumes.
- Update application statuses.
- Maintain private recruiter notes.
- Track application status history.
- Schedule, reschedule, complete, and cancel interviews.

### Recruitment Analytics
- Recruitment KPI dashboard.
- Application status distribution.
- Application conversion metrics.
- Monthly application trends.
- Applications by job.
- Job performance overview.
- Upcoming interview information.

### Additional Capabilities
- Role-based access control.
- Resume file validation.
- Application history tracking.
- Email notification infrastructure.
- Automated tests for important application workflows.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, Bootstrap |
| Database | MySQL |
| Authentication | Django Authentication |
| Data Visualization | Chart.js |
| Version Control | Git and GitHub |
| Testing | Django Test Framework |

## Project Architecture

```text
JobApplicationPlatform/
│
├── accounts/       # Authentication, profiles, dashboards
├── companies/      # Company management
├── jobs/           # Job posting and management
├── applications/   # Applications and status tracking
├── resumes/        # Resume-related functionality
├── interviews/     # Interview scheduling and management
├── analytics/      # Recruiter analytics dashboard
├── config/         # Django project configuration
├── media/          # Uploaded media files
├── static/         # Static assets
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pavan-git8/JobPortal.git
cd JobPortal
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=job_application_platform
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
DEFAULT_FROM_EMAIL=noreply@jobportal.local
```

Configure your local MySQL database and update the credentials accordingly.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## Testing

Run the automated test suite:

```bash
python manage.py test
```

The current test suite contains 15 passing tests covering important application functionality.

## Future Enhancements

- Real email delivery and notification improvements.
- REST API development.
- Advanced candidate search and filtering.
- Resume parsing and skill extraction.
- AI-based job recommendations.
- Deployment using a cloud platform.
- Enhanced analytics and reporting.

## Developer

**Pavan T S**

GitHub: https://github.com/Pavan-git8

---

*This project was developed as a full-stack learning and portfolio project to demonstrate backend development, database integration, authentication, file handling, workflow management, analytics, and software testing.*
