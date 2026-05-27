# Fur GroomMed - Project Documentation
## B.Sc Computer Science Final Year Project

---

## 1. INTRODUCTION

### 1.1 Project Title
**Fur GroomMed – Pet Grooming and Veterinary Appointment Booking System**

### 1.2 Project Overview
Fur GroomMed is a comprehensive web-based application designed to streamline the appointment booking process for pet grooming and veterinary services. The system provides a user-friendly interface for pet owners to manage their pets' profiles and book appointments, while offering administrators powerful tools to manage services and appointments efficiently.

### 1.3 Purpose
The purpose of this project is to develop an online platform that:
- Simplifies the appointment booking process for pet owners
- Reduces manual work for pet care service providers
- Eliminates scheduling conflicts through automated booking management
- Provides a centralized system for managing pets, services, and appointments

---

## 2. PROBLEM STATEMENT

### 2.1 Current Challenges
Traditional pet care facilities face several operational challenges:

1. **Manual Booking Process**: Phone-based appointments are time-consuming and error-prone
2. **Double Booking Issues**: Without a centralized system, scheduling conflicts are common
3. **Limited Accessibility**: Customers can only book during business hours
4. **Poor Record Keeping**: Paper-based records are difficult to maintain and search
5. **No Real-time Updates**: Customers cannot track their booking status easily

### 2.2 Need for Automation
The pet care industry requires a digital transformation to:
- Improve operational efficiency
- Enhance customer experience
- Reduce human errors
- Enable 24/7 booking availability
- Maintain comprehensive digital records

---

## 3. OBJECTIVES

### 3.1 Primary Objectives
1. Develop a secure user authentication system
2. Implement pet profile management functionality
3. Create a service catalog with pricing information
4. Build an appointment booking system with conflict prevention
5. Design an admin dashboard for system management

### 3.2 Secondary Objectives
1. Create a responsive, mobile-friendly user interface
2. Implement form validation and error handling
3. Ensure data security through proper authentication
4. Make the system deployment-ready for cloud platforms

---

## 4. SCOPE

### 4.1 In Scope
- User registration and authentication
- Pet profile CRUD operations
- Service management (admin)
- Appointment booking with date/time selection
- Booking status tracking (Pending, Approved, Completed, Cancelled)
- Admin dashboard with statistics
- Responsive web design

### 4.2 Out of Scope (Future Enhancements)
- Online payment integration
- Email/SMS notifications
- Mobile application
- Multi-location support
- Staff management
- Inventory management

---

## 5. METHODOLOGY

### 5.1 Development Approach
This project follows the **Agile Software Development Methodology** with iterative development cycles:

1. **Planning Phase**: Requirements gathering and system design
2. **Design Phase**: Database schema and UI/UX design
3. **Development Phase**: Iterative implementation of features
4. **Testing Phase**: Unit testing and integration testing
5. **Deployment Phase**: Production deployment preparation

### 5.2 Software Development Life Cycle (SDLC)
```
Requirements → Design → Implementation → Testing → Deployment → Maintenance
```

---

## 6. TOOLS AND TECHNOLOGIES

### 6.1 Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.6 | Programming Language |
| Django | 2.0 | Web Framework |
| SQLite | 3.x | Database |

### 6.2 Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| HTML | 5 | Markup Language |
| CSS | 3 | Styling |
| Bootstrap | 4 | CSS Framework |
| JavaScript | ES6 | Client-side Logic |
| jQuery | 3.5 | DOM Manipulation |
| Font Awesome | 5 | Icons |

### 6.3 Development Tools
| Tool | Purpose |
|------|---------|
| VS Code | Code Editor |
| Git | Version Control |
| GitHub | Repository Hosting |
| Chrome DevTools | Debugging |

---

## 7. SYSTEM ARCHITECTURE

### 7.1 Architecture Pattern
The system follows the **Model-View-Template (MVT)** architecture pattern used by Django:

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT (Browser)                      │
│                    HTML/CSS/JavaScript                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                         URL Router                           │
│                      (urls.py files)                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                          VIEWS                               │
│              (Business Logic - views.py)                     │
└─────────────────────────────────────────────────────────────┘
                    │                   │
                    ▼                   ▼
┌─────────────────────────┐   ┌───────────────────────────────┐
│        MODELS           │   │         TEMPLATES              │
│   (Database Schema)     │   │    (HTML Templates)            │
│     models.py           │   │   templates/*.html             │
└─────────────────────────┘   └───────────────────────────────┘
            │
            ▼
┌─────────────────────────┐
│       DATABASE          │
│        (SQLite)         │
└─────────────────────────┘
```

### 7.2 Application Structure
```
fur_groomed/
├── accounts/     → User Authentication Module
├── pets/         → Pet Management Module
├── services/     → Service Catalog Module
├── bookings/     → Appointment Booking Module
├── templates/    → HTML Templates
└── static/       → CSS, JavaScript, Images
```

---

## 8. DATABASE DESIGN

### 8.1 ER Diagram Description

**Entities:**
1. **User** (Django built-in): Stores user credentials and profile
2. **Pet**: Stores pet information linked to users
3. **Service**: Stores service details and pricing
4. **Booking**: Stores appointment information

**Relationships:**
- User (1) → Pet (N): One user can own multiple pets
- User (1) → Booking (N): One user can make multiple bookings
- Pet (1) → Booking (N): One pet can have multiple bookings
- Service (1) → Booking (N): One service can be booked multiple times

### 8.2 Data Dictionary

#### Pet Table
| Field | Type | Constraints |
|-------|------|-------------|
| id | Integer | Primary Key |
| owner | ForeignKey | References User |
| name | CharField(100) | Not Null |
| species | CharField(20) | Choices |
| breed | CharField(100) | Not Null |
| age | PositiveInteger | Not Null |
| weight | DecimalField | Nullable |
| notes | TextField | Nullable |

#### Service Table
| Field | Type | Constraints |
|-------|------|-------------|
| id | Integer | Primary Key |
| name | CharField(200) | Not Null |
| category | CharField(20) | Choices |
| description | TextField | Not Null |
| price | DecimalField | Not Null |
| duration | PositiveInteger | Default: 60 |
| is_active | BooleanField | Default: True |

#### Booking Table
| Field | Type | Constraints |
|-------|------|-------------|
| id | Integer | Primary Key |
| user | ForeignKey | References User |
| pet | ForeignKey | References Pet |
| service | ForeignKey | References Service |
| appointment_date | DateField | Not Null |
| appointment_time | CharField | Choices |
| status | CharField(20) | Default: PENDING |
| notes | TextField | Nullable |

---

## 9. TIMELINE

| Week | Tasks |
|------|-------|
| 1-2 | Requirements Analysis, Project Setup |
| 3-4 | Database Design, User Authentication |
| 5-6 | Pet Management Module |
| 7-8 | Service Management Module |
| 9-10 | Booking System Implementation |
| 11-12 | Admin Dashboard, UI Enhancement |
| 13-14 | Testing, Bug Fixes, Documentation |
| 15-16 | Final Review, Deployment Preparation |

---

## 10. EXPECTED OUTCOMES

### 10.1 Deliverables
1. Fully functional web application
2. Source code with documentation
3. Database with sample data
4. User manual
5. Technical documentation
6. Deployment guide

### 10.2 Benefits
- **For Pet Owners**: Convenient 24/7 booking, booking history tracking
- **For Administrators**: Efficient management, reduced manual work
- **For Business**: Improved customer satisfaction, better organization

---

## 11. TESTING

### 11.1 Testing Types
1. **Unit Testing**: Individual function testing
2. **Integration Testing**: Module interaction testing
3. **User Acceptance Testing**: End-user validation
4. **Security Testing**: Authentication and authorization testing

### 11.2 Test Cases Summary
| Module | Test Cases | Status |
|--------|------------|--------|
| Authentication | Login, Register, Logout | Passed |
| Pet Management | Add, Edit, Delete, View | Passed |
| Services | List, Add, Edit, Toggle | Passed |
| Bookings | Create, View, Cancel, Status Update | Passed |

---

## 12. CONCLUSION

Fur GroomMed successfully addresses the challenges faced by pet care service providers in managing appointments. The system provides a robust, user-friendly platform for both customers and administrators, demonstrating practical application of web development concepts learned during the B.Sc Computer Science program.

The project showcases proficiency in:
- Python programming
- Django web framework
- Database design and management
- Frontend development with Bootstrap
- Software engineering principles

---

## 13. REFERENCES

1. Django Documentation - https://docs.djangoproject.com/
2. Bootstrap Documentation - https://getbootstrap.com/docs/
3. Python Documentation - https://docs.python.org/
4. W3Schools - https://www.w3schools.com/
5. MDN Web Docs - https://developer.mozilla.org/

---

*Document prepared for B.Sc Computer Science Final Year Project Submission*
