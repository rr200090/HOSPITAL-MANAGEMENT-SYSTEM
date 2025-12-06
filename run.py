"""
Hospital Management System - Run Script
This script runs the Flask application
"""

from app import app, db, create_admin, create_default_departments

if __name__ == '__main__':
    with app.app_context():
        # Create database tables
        db.create_all()
        print("Database tables created successfully!")
        
        # Create default admin
        create_admin()
        
        # Create default departments
        create_default_departments()
        
        print("\n" + "="*50)
        print("Hospital Management System")
        print("="*50)
        print("\nDefault Admin Credentials:")
        print("Username: admin")
        print("Password: admin123")
        print("\nApplication is running on: http://127.0.0.1:5000")
        print("="*50 + "\n")
    
    # Run the Flask application
    app.run(debug=True, host='0.0.0.0', port=5000)
