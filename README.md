<<<<<<< HEAD
# Fur GroomMed - Pet Grooming and Veterinary Appointment Booking System

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Django](https://img.shields.io/badge/Django-5.1-green)
![Bootstrap](https://img.shields.io/badge/Bootstrap-4-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Tests](https://img.shields.io/badge/tests-pytest-brightgreen)
![Docker](https://img.shields.io/badge/docker-ready-blue)

A comprehensive web-based platform for pet owners to book grooming and veterinary appointments online, with efficient admin management capabilities.

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [Deployment](#deployment)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

## 📖 About

Fur GroomMed is a B.Sc Computer Science Final Year Project that addresses the need for an efficient online appointment booking system for pet care services. The platform allows pet owners to register, add their pets, browse services, and book appointments while providing administrators with comprehensive tools to manage the entire system.

### Problem Statement

Traditional pet care booking systems rely on phone calls and manual scheduling, leading to:
- Inefficient appointment management
- Double bookings and scheduling conflicts
- Limited service visibility for customers
- Difficulty in tracking booking history

### Solution

Fur GroomMed provides:
- 24/7 online booking availability
- Automatic double-booking prevention
- Real-time booking status updates
- Comprehensive admin dashboard

## ✨ Features

### User Features
- User registration with email validation
- Secure login/logout with Django authentication
- Add, edit, and delete pet profiles
- Browse grooming and veterinary services
- Book appointments with date/time selection
- View booking history and status
- Cancel pending/approved bookings

### Admin Features
- Secure admin dashboard
- View and manage all users
- Add, edit, delete services
- Approve/reject bookings
- Mark bookings as completed
- System statistics overview

### System Features
- Double booking prevention
- Responsive mobile-friendly design
- CSRF protection
- Form validation
- Django messages framework

## 🛠 Tech Stack

| Category | Technology |
|----------|------------|
|| Backend | Python 3.11+, Django 5.1+ |
| Database | SQLite (dev), PostgreSQL (production) |
| Frontend | HTML5, CSS3, Bootstrap 4 |
| JavaScript | jQuery |
| Icons | Font Awesome 5 |
| Email | Django Email Backend |
| Testing | Pytest, pytest-django |
| Deployment | Docker, PythonAnywhere, Render |
| CI/CD | Docker Compose ready |

## 🚀 Installation

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- Git
- Docker (optional, for containerized setup)

### Method 1: Traditional Setup

#### Step 1: Clone the Repository
```bash
git clone https://github.com/Samkisha1609/fur_groomed.git
cd fur_groomed
```

#### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 4: Set Up Environment Variables
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and update with your values
# Generate a new SECRET_KEY:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# Update the following in .env:
# - SECRET_KEY (use the generated key above)
# - DEBUG=True (for development)
# - ALLOWED_HOSTS=localhost,127.0.0.1
```

#### Step 5: Create Logs Directory
```bash
mkdir logs
```

#### Step 6: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

#### Step 7: Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

#### Step 8: Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

### Method 2: Docker Setup (Recommended)

#### Step 1: Clone and Configure
```bash
git clone https://github.com/Samkisha1609/fur_groomed.git
cd fur_groomed
cp .env.example .env
# Edit .env as needed
```

#### Step 2: Build and Run with Docker Compose
```bash
# Build and start services
docker-compose up --build

# In another terminal, run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser
```

Visit `http://localhost:8000` in your browser.

#### Stop the application:
```bash
docker-compose down
```

## 📁 Project Structure

```
fur_groomed/
├── fur_groomed/           # Main project configuration
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI configuration
├── accounts/              # User authentication app
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── pets/                  # Pet management app
│   ├── models.py          # Pet model
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── services/              # Services management app
│   ├── models.py          # Service model
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── bookings/              # Appointment booking app
│   ├── models.py          # Booking model
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── templates/             # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── about.html
│   ├── accounts/
│   ├── pets/
│   ├── services/
│   └── bookings/
├── static/                # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── manage.py
├── requirements.txt
└── README.md
```

## 🗄 Database Schema

### Entity Relationship Diagram

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│    User     │     │     Pet     │     │   Service   │
├─────────────┤     ├─────────────┤     ├─────────────┤
│ id (PK)     │     │ id (PK)     │     │ id (PK)     │
│ username    │◄────│ owner (FK)  │     │ name        │
│ email       │     │ name        │     │ category    │
│ password    │     │ species     │     │ description │
│ first_name  │     │ breed       │     │ price       │
│ last_name   │     │ age         │     │ duration    │
│ is_staff    │     │ weight      │     │ is_active   │
└─────────────┘     │ notes       │     └─────────────┘
                    └─────────────┘            │
                           │                   │
                           │     ┌─────────────┴──────────────┐
                           │     │                            │
                           ▼     ▼                            │
                    ┌─────────────────┐                       │
                    │     Booking     │                       │
                    ├─────────────────┤                       │
                    │ id (PK)         │                       │
                    │ user (FK)       │◄──────────────────────┘
                    │ pet (FK)        │
                    │ service (FK)    │
                    │ appointment_date│
                    │ appointment_time│
                    │ status          │
                    │ notes           │
                    │ admin_notes     │
                    └─────────────────┘
```

### Model Relationships
- **User → Pet**: One-to-Many (One user can have multiple pets)
- **User → Booking**: One-to-Many (One user can have multiple bookings)
- **Pet → Booking**: One-to-Many (One pet can have multiple bookings)
- **Service → Booking**: One-to-Many (One service can be in multiple bookings)

## 🌐 Deployment

### PythonAnywhere Deployment

1. Create account at pythonanywhere.com
2. Upload project files
3. Create virtual environment
4. Configure WSGI file
5. Set `DEBUG = False`
6. Add domain to `ALLOWED_HOSTS`
7. Collect static files:
```bash
python manage.py collectstatic
```

### Render Deployment

1. Create `render.yaml` configuration
2. Connect GitHub repository
3. Set environment variables
4. Deploy automatically on push

## ✅ Recent Improvements (2026)

- [x] Environment variable configuration with python-decouple
- [x] Security hardening (HTTPS, HSTS, XSS protection)
- [x] PostgreSQL support with dj-database-url
- [x] Comprehensive logging configuration
- [x] Email notification system
- [x] Pagination for booking lists
- [x] Database query optimization (select_related/prefetch_related)
- [x] Model validation constraints (age limits, booking lead time)
- [x] Database indexes for performance
- [x] Docker containerization support
- [x] Comprehensive test suite with pytest
- [x] Development requirements (black, flake8, isort)
- [x] Media file handling
- [x] **Demo Payment Gateway System** (Card, PayPal, M-Pesa, Cash)

## 🔮 Future Enhancements

- [x] **Demo payment system** (implemented for demonstration)
- [ ] Real payment gateway integration (Stripe/PayPal API)
- [ ] SMS appointment reminders (Twilio)
- [ ] Mobile app (React Native/Flutter)
- [ ] Customer rating and review system
- [ ] User profile with contact information
- [ ] Staff scheduling and management
- [ ] Inventory management for products
- [ ] Multi-branch support
- [ ] Analytics and reporting dashboard
- [ ] Celery for async tasks and scheduled reminders
- [ ] REST API with Django REST Framework

## 🧪 Running Tests

### Using pytest
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest bookings/tests/test_models.py

# Run tests with verbose output
pytest -v
```

### Using Docker
```bash
docker-compose exec web pytest
```

## 🔧 Development Tools

### Code Formatting
```bash
# Format code with black
black .

# Sort imports with isort
isort .

# Lint with flake8
flake8 .
```

## 🔒 Security Checklist for Production

- [ ] Set `DEBUG=False` in production
- [ ] Use a strong, randomly generated `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS` with your domain
- [ ] Use PostgreSQL database
- [ ] Enable HTTPS and set `SECURE_SSL_REDIRECT=True`
- [ ] Set `SESSION_COOKIE_SECURE=True`
- [ ] Set `CSRF_COOKIE_SECURE=True`
- [ ] Configure `SECURE_HSTS_SECONDS` (recommended: 31536000)
- [ ] Set up proper email backend (SMTP)
- [ ] Configure proper logging and monitoring
- [ ] Use environment variables for all secrets
- [ ] Set up regular database backups
- [ ] Configure firewall rules
- [ ] Use a reverse proxy (Nginx) with SSL/TLS

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/NewFeature`)
3. Commit changes (`git commit -m 'Add NewFeature'`)
4. **Run tests** (`pytest`)
5. **Format code** (`black . && isort .`)
6. Push to branch (`git push origin feature/NewFeature`)
7. Open Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**B.Sc Computer Science Final Year Project**

---

⭐ Star this repository if you found it helpful!
=======
# veterinary-appointment-system
>>>>>>> e00d824b29e673d146c2269eabd312e770985bdf
