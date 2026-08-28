# VelocityRent - Online Car Rental Management System

A premium, modern Online Car Rental Management System built using Python, Django, SQLite, and CSS. The application features a glassmorphic aesthetic, interactive client dashboards, responsive layouts, and robust role-based authentication.

---

## 🚀 Key Features

### 👤 Role-Based Portals & Authentication
* **Admin Dashboard:** Staff members can register cars, remove listings, view global customer booking reports, and approve pending booking requests in real-time.
* **Customer Dashboard:** Regular users can set up and edit their profile details (with driver's license tracking), browse available fleet vehicles, submit booking requests, and track their booking history.
* **Dual Login Flows:** Separate custom templates and auth pipelines for general customers and administrative staff.

### 🚗 Fleet & Reservation Management
* **Inventory Management:** Full CRUD operations for vehicles, capturing make, model, registration plates, manufacturing year, seating configuration, and hourly rental rates.
* **Interactive Booking System:** Multi-step reservation form allowing users to select cars, locations, simulated payments, and dates. Includes a **dynamic cost calculator** estimating costs in real-time before booking.
* **Direct Booking Actions:** Users can click "Book Now" from any vehicle card in the catalog to auto-populate specifications inside the booking configuration panel.
* **One-Click Approval:** Admins can instantly review pending requests and approve/confirm them directly from the web reports panel with a single click.

---

## 🛠️ Technology Stack
* **Backend:** Python 3.14+, Django 6.1 (Model-View-Template architecture)
* **Database:** SQLite (SQL backend integration with Django ORM)
* **Frontend:** HTML5, Vanilla CSS3 (Custom Glassmorphism theme, smooth micro-animations, responsive grid systems, and Boxicons)
* **Authentication:** Built-in Django auth system with custom decorators and staff-validation middleware.

---

## ⚙️ Setup and Installation

### 1. Prerequisites
Make sure you have **Python 3.x** and **pip** installed.

### 2. Clone and Initialize Project
Open your terminal in the project directory:

```powershell
# Create database migrations
python manage.py makemigrations

# Apply migrations and build SQLite database
python manage.py migrate
```

### 3. Run Development Server
```powershell
python manage.py runserver
```

Now, navigate to `http://127.0.0.1:8000/` in your browser.

---

## 🔐 Administrator Account

Create an administrator account locally or from the hosting provider's shell:

```powershell
python manage.py createsuperuser
```

Do not commit passwords or an existing `db.sqlite3` file to a public repository.

---

## 📂 Project Architecture

```
Car Rental Management System/
│
├── car_rental_online/          # Project configuration directory
│   ├── settings.py            # Global settings (static files, template paths, database)
│   ├── urls.py                # Main project-level routing configuration
│   └── ...
│
├── car_rental/                 # Application directory
│   ├── migrations/            # Database schema migrations
│   ├── admin.py               # Django Admin registration config
│   ├── models.py              # Schema definitions (car, Bookcar, allotcar, profile)
│   ├── views.py               # View logic (authentication, dashboards, booking flow)
│   ├── urls.py                # App-level routing configuration
│   └── ...
│
├── static/                     # Static media directories
│   ├── css/
│   │   └── index.css          # Core responsive glassmorphic stylesheet
│   └── images/
│       └── hero_car.png       # Generated banner graphic asset
│
├── template/                   # Rendered templates (MVT views)
│   ├── base.html              # Core skeleton layout & responsive navbar
│   ├── home.html              # Landing homepage & key highlights
│   ├── user.html / admin.html # Login templates
│   ├── register.html          # Registration form
│   ├── rental.html            # User dashboard
│   ├── create.html            # User profile detail & updater
│   ├── browse.html            # Catalog displaying fleet items
│   ├── book.html              # Booking form & cost estimator script
│   └── history.html           # Unified booking history table / admin reports
│
└── manage.py                   # Django CLI utility
```
