from app import app
from database import db
from models import User

def init_database():
    """Initialize the database and create an admin user"""
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")
        
        # Check if admin already exists
        admin = User.query.filter_by(email='admin@jobportal.com').first()
        if admin:
            print("Admin user already exists!")
        else:
            # Create admin user
            admin = User(
                username='admin',
                email='admin@jobportal.com',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("Admin user created successfully!")
            print("Email: admin@jobportal.com")
            print("Password: admin123")
            print("Please change the password after first login!")

if __name__ == '__main__':
    init_database()
