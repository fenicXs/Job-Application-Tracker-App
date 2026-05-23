# Job Application Tracker

A full-stack job application tracking system built with **FastAPI**, **PostgreSQL**, and **N8N automation**. Automatically scrapes new job postings from GitHub, sends Gmail alerts, tracks your applications, and generates AI-tailored LaTeX resumes compiled to PDF — all triggered with a single click.

---

## Features

- **Application Tracker** — Add, edit, delete, and update the status of job applications
- **Job Leads** — Automatically populated from GitHub's [SimplifyJobs/New-Grad-Positions](https://github.com/SimplifyJobs/New-Grad-Positions) repo
- **Stats Dashboard** — Live counts of applications by status (Applied, Interview, Offer, Rejected)
- **N8N Automation** — Three automated workflows running in the background
- **AI Resume Tailoring** — Groq AI rewrites your LaTeX resume summary and reorders skills per job, compiles to PDF, and emails it to you
- **Gmail Alerts** — Get notified when new jobs are scraped and when you apply

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python) |
| Database | PostgreSQL 18 (Docker) |
| ORM | SQLAlchemy + Alembic |
| Frontend | Jinja2 + HTMX + Tailwind CSS |
| Automation | N8N (self-hosted) |
| AI | Groq API (llama-3.3-70b-versatile) |
| PDF Generation | MiKTeX (pdflatex) |
| Containerization | Docker |

---

## Project Structure

```
Job-Application-Tracker-App/
├── main.py                        # FastAPI app entry point
├── .env                           # Environment variables
├── requirements.txt               # Python dependencies
├── alembic.ini                    # Alembic config
├── resume/
│   └── AImain.tex                 # Base LaTeX resume
├── resume_output/
│   └── tailored_resume.pdf        # AI-generated tailored resume
├── alembic/
│   └── versions/                  # Database migrations
├── app/
│   ├── config.py                  # Settings (pydantic-settings)
│   ├── database.py                # SQLAlchemy engine + session
│   ├── dependencies.py            # get_db, verify_api_key
│   ├── models/
│   │   ├── application.py         # applications table
│   │   └── job_lead.py            # job_leads table
│   ├── schemas/
│   │   ├── application.py         # ApplicationCreate/Update/Response
│   │   └── job_lead.py            # JobLeadCreate/Response
│   ├── crud/
│   │   ├── application.py         # CRUD for applications
│   │   └── job_lead.py            # CRUD for job leads
│   ├── routes/
│   │   ├── applications.py        # /applications/* routes
│   │   ├── jobs.py                # /jobs/* routes
│   │   ├── webhooks.py            # /webhooks/* routes (N8N → DB)
│   │   ├── resume.py              # /resume/tex route
│   │   └── stats.py               # /stats route
│   ├── services/
│   │   └── notification.py        # N8N webhook notifications
│   └── templates/
│       ├── base.html              # Base layout with navbar
│       ├── index.html             # Applications page
│       ├── jobs.html              # Job Leads page
│       └── partials/              # HTMX partial templates
```

---

## N8N Workflows

### Workflow 1 — Job Leads Scraper
Runs every hour automatically.

```
Schedule Trigger
  → Fetch GitHub README (SimplifyJobs/New-Grad-Positions)
  → Code Node: Parse HTML table, filter by role keywords + last 3 days
  → Check existing job_leads + applications (deduplication)
  → POST new jobs to /webhooks/applications/ (FastAPI)
  → Aggregate → Gmail summary of new jobs added
```

### Workflow 2 — AI Resume Tailor
Triggered when you click **Apply** on a job lead.

```
Webhook (POST /webhook/resume-tailor)
  → Fetch base resume .tex from FastAPI
  → Groq AI: Generate tailored Summary + reorder Skills
  → Code Node: Inject AI output into full LaTeX template
  → Write .tex to disk
  → Execute Command: pdflatex → PDF
  → Read PDF binary
  → Gmail: Send PDF as attachment
```

### Workflow 3 — Application Alert
Triggered on application status changes.

```
Webhook (POST from FastAPI notification service)
  → Gmail: Send formatted alert with event type, position, company
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Applications dashboard |
| POST | `/applications/` | Add new application (form) |
| POST | `/applications/{id}/update` | Update application |
| DELETE | `/applications/{id}/delete` | Delete application |
| GET | `/applications/{id}/edit` | Edit form (HTMX partial) |
| GET | `/applications/{id}/cancel` | Cancel edit (HTMX partial) |
| GET | `/applications/list` | All applications as JSON |
| GET | `/stats` | Stats card (HTMX partial) |
| GET | `/jobs` | Job leads dashboard |
| GET | `/jobs/leads` | All job leads as JSON |
| POST | `/jobs/{id}/apply` | Apply to lead (opens URL + triggers resume) |
| POST | `/jobs/{id}/applied` | Mark as applied (moves to applications) |
| DELETE | `/jobs/{id}/dismiss` | Dismiss job lead |
| GET | `/resume/tex` | Serve base LaTeX resume as plain text |
| POST | `/webhooks/applications/` | N8N → create job lead (API key required) |

---

## Setup

### Prerequisites
- Python 3.11+
- Docker Desktop
- MiKTeX (for pdflatex)
- N8N (self-hosted)
- Groq API key (free at console.groq.com)

### 1. Clone and install dependencies
```bash
git clone https://github.com/yourusername/job-application-tracker.git
cd Job-Application-Tracker-App
pip install -r requirements.txt
```

### 2. Start PostgreSQL with Docker
```bash
docker run -d \
  --name fastapi-postgres \
  -e POSTGRES_USER=myuser \
  -e POSTGRES_PASSWORD=passcode \
  -e POSTGRES_DB=job_tracker \
  -p 5433:5432 \
  postgres:18-alpine
```

### 3. Configure environment variables
Create a `.env` file:
```env
DATABASE_URL=postgresql://myuser:passcode@localhost:5433/job_tracker
API_KEY=your_api_key_here
N8N_WEBHOOK_URL=http://localhost:5678/webhook-test/job-tracker
RESUME_WEBHOOK_URL=http://localhost:5678/webhook/resume-tailor
```

### 4. Run database migrations
```bash
alembic upgrade head
```

### 5. Add your LaTeX resume
Place your `.tex` resume file at:
```
resume/AImain.tex
```

### 6. Start the app
```bash
uvicorn main:app --reload
```

Visit `http://127.0.0.1:8000`

---

## How It Works

### Job Lead Flow
1. N8N scraper runs hourly, fetches GitHub job listings
2. Filters by role keywords (software engineer, ML engineer, etc.) and last 3 days
3. Deduplicates against both `job_leads` and `applications` tables
4. New jobs appear on the `/jobs` page

### Apply Flow
1. Click **Apply** on a job lead → opens company job portal in new tab
2. FastAPI receives POST → creates application record → triggers N8N resume webhook
3. N8N fetches your `.tex` resume → Groq tailors it → pdflatex compiles it → emails PDF to you
4. Job lead is removed from the leads table

### Applied Flow
1. Click **Applied** on a job lead → moves to applications table with today's date
2. Dismiss → removes from leads without applying

---

## Environment Variables

| Variable | Description |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string |
| `API_KEY` | Secret key for N8N → FastAPI webhook authentication |
| `N8N_WEBHOOK_URL` | N8N webhook URL for application event alerts |
| `RESUME_WEBHOOK_URL` | N8N webhook URL for resume tailoring workflow |

---

## Author

**Pradeep Krishnamoorthy**  
[linkedin.com/in/pradeep-k238](https://linkedin.com/in/pradeep-k238) | [github.com/fenicXs](https://github.com/fenicXs)
