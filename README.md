# Hospital Management System

A comprehensive web-based Hospital Management System built with Flask, SQLAlchemy, and Bootstrap.

## Features

### Admin Features
- Dashboard with statistics (doctors, patients, appointments)
- Add, edit, and manage doctor profiles
- View and manage patient information
- View all appointments and their status
- Manage departments and specializations
- Search functionality for doctors and patients

### Doctor Features
- Personal dashboard with today's and upcoming appointments
- View assigned appointments
- Mark appointments as completed with treatment details
- Add diagnosis, prescriptions, and treatment notes
- View patient history
- Manage weekly availability schedule

### Patient Features
- Register and login to the system
- Browse doctors by specialization and department
- View doctor profiles and availability
- Book appointments with available doctors
- View appointment history
- Reschedule or cancel upcoming appointments
- Access complete medical history and treatment records
- Update personal profile

## Technology Stack

- **Backend**: Flask 3.0.0
- **Database**: SQLite (with SQLAlchemy ORM)
- **Authentication**: Flask-Login
- **Frontend**: Jinja2 Templates, HTML5, CSS3, Bootstrap 5
- **Icons**: Bootstrap Icons

## Project Structure

```
MAD1/
├── app.py                  # Main application file
├── models.py               # Database models
├── requirements.txt        # Python dependencies
├── routes/
│   ├── admin_routes.py     # Admin routes and controllers
│   ├── doctor_routes.py    # Doctor routes and controllers
│   ├── patient_routes.py   # Patient routes and controllers
│   └── api_routes.py       # API endpoints
├── templates/
│   ├── base.html           # Base template
│   ├── index.html          # Landing page
│   ├── login.html          # Login page
│   ├── register.html       # Patient registration
│   ├── admin/              # Admin templates
│   ├── doctor/             # Doctor templates
│   └── patient/            # Patient templates
└── static/
    └── css/
        └── style.css       # Custom CSS styles
```

## Database Schema

### Tables
1. **Admin**: System administrators
2. **Department**: Medical departments/specializations
3. **Doctor**: Doctor profiles with specialization, experience, and fees
4. **Patient**: Patient information and medical details
5. **DoctorAvailability**: Doctor schedule for next 7 days
6. **Appointment**: Appointment bookings with status tracking
7. **Treatment**: Treatment records with diagnosis and prescriptions

## Installation & Setup

1. **Clone/Download the project**
   ```bash
   cd MAD1
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and go to: `http://127.0.0.1:5000`

## Default Admin Credentials

- **Username**: admin
- **Password**: admin123

## Key Functionalities

### Appointment Management
- Prevents double booking (same doctor, date, time)
- Status tracking: Booked → Completed → Cancelled
- Automatic validation of doctor availability
- Patient can reschedule or cancel upcoming appointments

### Treatment Records
- Comprehensive treatment documentation
- Diagnosis and prescription tracking
- Lab test recommendations
- Follow-up date scheduling
- Complete patient history accessible to doctors

### Search & Filter
- Search doctors by name, specialization, or department
- Search patients by name, email, or phone
- Filter appointments by status
- Department-wise doctor browsing

### Validation
- HTML5 form validation
- Backend validation for all inputs
- Duplicate prevention for appointments
- Access control based on user roles

## API Endpoints

The system includes RESTful API endpoints for:
- `/api/departments` - CRUD operations for departments
- `/api/doctors` - Get doctors list and details
- `/api/appointments` - Manage appointments
- `/api/patients` - Patient information
- `/api/stats/dashboard` - Dashboard statistics

## Security Features

- Password hashing using Werkzeug
- Flask-Login session management
- Role-based access control
- CSRF protection (Flask default)

## Database Initialization

The application automatically:
- Creates all database tables on first run
- Creates default admin user
- Populates default departments (Cardiology, Neurology, etc.)

## Future Enhancements

- Email notifications for appointments
- SMS reminders
- Online payment integration
- Prescription PDF generation
- Advanced reporting and analytics
- Doctor ratings and reviews

## Notes

- The database file (`hospital.db`) is created automatically
- No manual database setup required
- All timestamps are in UTC
- Appointment slots are validated against doctor availability

## Support

For issues or questions, please refer to the project documentation or contact the development team.

## License

This project is created for educational purposes as part of MAD1 course requirements.
