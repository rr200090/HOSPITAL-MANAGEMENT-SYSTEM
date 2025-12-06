from flask import Flask, render_template, redirect, url_for, flash, request, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_mail import Mail
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, Admin, Doctor, Patient, Department, Appointment, Treatment
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Load configuration from config.py
from config import Config
app.config.from_object(Config)

# Override with environment variables if present
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS', 'True').lower() == 'true'
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER', os.getenv('MAIL_USERNAME'))

db.init_app(app)

# Initialize Flask-Mail
mail = Mail(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    user_type, user_id = user_id.split('-')
    if user_type == 'admin':
        return Admin.query.get(int(user_id))
    elif user_type == 'doctor':
        return Doctor.query.get(int(user_id))
    elif user_type == 'patient':
        return Patient.query.get(int(user_id))
    return None

def create_admin():
    """Create default admin if not exists"""
    admin = Admin.query.filter_by(username='admin').first()
    if not admin:
        admin = Admin(
            username='admin',
            email='admin@hospital.com',
            password=generate_password_hash('admin123'),
            full_name='System Administrator'
        )
        db.session.add(admin)
        db.session.commit()
        print("Admin created successfully!")

def create_default_departments():
    """Create default departments"""
    departments = [
        {'name': 'Cardiology', 'description': 'Heart and cardiovascular diseases'},
        {'name': 'Neurology', 'description': 'Brain and nervous system disorders'},
        {'name': 'Orthopedics', 'description': 'Bone and joint problems'},
        {'name': 'Pediatrics', 'description': 'Child healthcare'},
        {'name': 'Dermatology', 'description': 'Skin diseases and conditions'},
        {'name': 'General Medicine', 'description': 'General health consultation'}
    ]
    
    for dept_data in departments:
        dept = Department.query.filter_by(name=dept_data['name']).first()
        if not dept:
            dept = Department(
                name=dept_data['name'],
                description=dept_data['description']
            )
            db.session.add(dept)
    
    db.session.commit()
    print("Departments created successfully!")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user_type = request.form.get('user_type')
        
        user = None
        if user_type == 'admin':
            user = Admin.query.filter_by(username=username).first()
        elif user_type == 'doctor':
            user = Doctor.query.filter_by(email=username).first()
        elif user_type == 'patient':
            user = Patient.query.filter_by(email=username).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials. Please try again.', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')
        phone = request.form.get('phone')
        address = request.form.get('address')
        date_of_birth = request.form.get('date_of_birth')
        gender = request.form.get('gender')
        
        # Check if patient already exists
        existing_patient = Patient.query.filter_by(email=email).first()
        if existing_patient:
            flash('Email already registered. Please login.', 'error')
            return redirect(url_for('register'))
        
        # Create new patient
        new_patient = Patient(
            full_name=full_name,
            email=email,
            password=generate_password_hash(password),
            phone=phone,
            address=address,
            date_of_birth=datetime.strptime(date_of_birth, '%Y-%m-%d') if date_of_birth else None,
            gender=gender
        )
        
        db.session.add(new_patient)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/dashboard')
@login_required
def dashboard():
    user_type = current_user.get_user_type()
    
    if user_type == 'admin':
        return redirect(url_for('admin.admin_dashboard'))
    elif user_type == 'doctor':
        return redirect(url_for('doctor.doctor_dashboard'))
    elif user_type == 'patient':
        return redirect(url_for('patient.patient_dashboard'))
    
    return redirect(url_for('index'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('index'))

# Import routes
from routes.admin_routes import admin_bp
from routes.doctor_routes import doctor_bp
from routes.patient_routes import patient_bp
from routes.api_routes import api_bp

app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(doctor_bp, url_prefix='/doctor')
app.register_blueprint(patient_bp, url_prefix='/patient')
app.register_blueprint(api_bp, url_prefix='/api')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        create_admin()
        create_default_departments()
    app.run(debug=True)
