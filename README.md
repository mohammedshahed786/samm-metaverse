# 🚀 SAMM Metaverse Internship Portal

A modern Django-based Internship Recruitment Portal developed as part of the **SAMM Metaverse Django Assessment**. The application enables candidates to apply for internship opportunities, upload resumes, and automatically analyzes resumes using AI-powered text extraction and skill identification.

---

## Project Documentation

- README.md – Setup and installation instructions
- DATABASE_SCHEMA.md – Database schema and table definitions

## 📌 Project Overview

The portal provides a seamless recruitment workflow for both applicants and recruiters.

Applicants can:
- Browse the company website
- Submit internship applications
- Upload resumes in PDF format
- Contact the company through a contact form

Recruiters can:
- Review submitted applications
- View extracted resume skills
- Read AI-generated resume summaries
- Download uploaded resumes
- Update application status
- Manage contact messages

---

# ✨ Features

## Candidate Portal

- Responsive modern website
- Home page
- About page
- Services page
- Careers page
- Contact page
- Internship Application Form
- Resume Upload (PDF)
- Responsive Bootstrap 5 UI
- Form validation
- Success/Error messages

---

## AI Resume Analysis

The system automatically performs:

- PDF Resume Text Extraction
- Technical Skill Identification
- AI-generated Resume Summary
- Resume metadata storage

Extracted information is automatically saved in the database.

---

## Recruiter Dashboard (Django Admin)

The admin panel allows recruiters to:

- View all applications
- Search applicants
- Filter by status
- Filter by position
- Filter by application date
- View extracted skills
- View AI summaries
- Download uploaded resumes
- Update candidate status
- View contact form submissions

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Programming Language |
| Django | Backend Framework |
| Bootstrap 5 | Frontend Framework |
| HTML5 | Frontend |
| CSS3 | Styling |
| JavaScript | Client-side Interactions |
| SQLite | Database |
| PyMuPDF (fitz) | Resume Text Extraction |

---

# 📂 Project Structure

```
samm-metaverse/
│
├── config/
│
├── core/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── resume_parser.py
│   ├── urls.py
│   └── views.py
│
├── media/
│   └── resumes/
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── components/
│   ├── includes/
│   └── pages/
│
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

# 🗄️ Database

The project uses **SQLite** as the default database.

Database models include:

### Application

Stores:

- Full Name
- Email
- Phone Number
- College
- Position Applied
- Resume
- Extracted Skills
- AI Summary
- Application Status
- Application Date

---

### ContactMessage

Stores:

- Name
- Email
- Subject
- Message
- Submission Date

---

# 🤖 Resume Processing Workflow

```
Candidate

      │

      ▼

Upload Resume (PDF)

      │

      ▼

PyMuPDF extracts text

      │

      ▼

Skill Extraction

      │

      ▼

AI Summary Generation

      │

      ▼

Save to SQLite Database

      │

      ▼

Recruiter views results in Django Admin
```

---

# 📥 Installation

## 1. Clone Repository

```bash
git clone <repository-url>
cd samm-metaverse
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Apply Migrations

```bash
python manage.py migrate
```

---

## 6. Create Superuser

```bash
python manage.py createsuperuser
```

---

## 7. Run Development Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

Admin Panel:

```
http://127.0.0.1:8000/admin/
```

---

# 👨‍💼 Django Admin Features

The recruiter/admin dashboard includes:

- Application Management
- Contact Message Management
- Resume Viewer
- Status Updates
- Search
- Filters
- Pagination
- Date Hierarchy
- AI Resume Summary
- Extracted Skills

---

# 📄 Resume Storage

Uploaded resumes are stored inside:

```
media/resumes/
```

Only the file path is stored in the SQLite database.

---

# 📸 Screenshots

You can add screenshots here before submitting.

Example:

```
screenshots/
│
├── home.png
├── careers.png
├── contact.png
├── admin-dashboard.png
└── application-details.png
```

Then include them like this:

```markdown
## Home Page

![Home](screenshots/home.png)

## Careers Page

![Careers](screenshots/careers.png)

## Admin Dashboard

![Admin](screenshots/admin-dashboard.png)
```

---

# 🔒 Validation

The application includes:

- CSRF Protection
- Server-side Form Validation
- PDF Resume Validation
- File Upload Handling
- Secure Django ORM Database Operations

---

# 🚀 Future Enhancements

Potential future improvements include:

- Job & Internship Management
- Applicant Login Portal
- Recruiter Dashboard Analytics
- Email Notifications
- Resume Ranking
- Interview Scheduling
- PostgreSQL Support
- Docker Deployment
- REST API Integration

---

# 📈 Project Highlights

✔ Responsive Bootstrap Interface

✔ Django MVC Architecture

✔ SQLite Database Integration

✔ AI-powered Resume Analysis

✔ Resume Upload

✔ Contact Form

✔ Recruiter Admin Dashboard

✔ Search & Filters

✔ Status Management

✔ Professional Project Structure

---

# 👤 Author

**Mohammed Shahed Hussain**

---

# 📄 License

This project was developed for educational and internship assessment purposes.