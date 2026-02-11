# Oxygen Fitness Studio

A full-stack gym management system with a public website, member system, and admin dashboard.

## Architecture

```
Frontend (Vue.js / Quasar)
        |
        | REST API
        ↓
Backend (Django + DRF)
        |
        ↓
PostgreSQL
```

## Features

### A) Public Website (Customer Facing)
- Gym introduction
- Membership plans
- Trainer details
- Gallery
- Enquiry form
- Online booking
- Available time slots view
- Live gym occupancy (how many members inside now)
- Contact & map

### B) Member System
- Member registration
- Membership plans
- Slot booking
- Attendance tracking
- Payment history
- Notifications (renewal reminders)

### C) Admin Dashboard (CRM Style)
- Total members
- Active members
- Gym traffic analysis
- Peak hours analytics
- Revenue reports
- Slot utilization
- Trainer assignment
- Enquiry conversion tracking

## Setup

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Edit with your settings
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data  # Optional: seed demo data
python manage.py runserver
```

### Frontend Setup

```bash
cd frontend
npm install
npx quasar dev
```

### Environment Variables

Copy `.env.example` to `.env` in the backend directory and configure:
- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode (True/False)
- `ALLOWED_HOSTS` - Comma-separated allowed hosts

## API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/api/docs/`
- API Root: `http://localhost:8000/api/`

## License

MIT License
