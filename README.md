# Job Portal Web Application

A mobile-responsive job portal web application built with Flask, SQLite, and Bootstrap. The application features role-based access control for Admins, Employers, and Jobseekers.

## Features

### User Roles

#### Admin
- Dashboard with statistics (daily, weekly, monthly, yearly)
- Manage jobs, employers, and jobseekers
- View all applications and users

#### Employer
- Register and login
- Post new job listings
- Edit and delete jobs
- View applications for posted jobs
- Dashboard with job statistics

#### Jobseeker
- Register and login
- Browse available jobs
- Apply for jobs with cover letter
- View application history
- Manage profile (education, experience, skills)

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite
- **Frontend**: HTML, Bootstrap 5
- **Authentication**: Flask-Login
- **Icons**: Font Awesome 6

## Project Structure

```
dpdp/
├── app.py                      # Main Flask application
├── models.py                   # Database models
├── routes.py                   # Application routes
├── requirements.txt            # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css          # Custom CSS styles
│   └── js/
│       └── script.js          # JavaScript functionality
└── templates/
    ├── base.html              # Base template with sidebar
    ├── index.html             # Landing page
    ├── login.html             # Login page
    ├── register.html          # Registration page
    ├── admin/
    │   ├── dashboard.html     # Admin dashboard
    │   ├── jobs.html          # Manage jobs
    │   ├── employers.html     # Manage employers
    │   └── jobseekers.html    # Manage jobseekers
    ├── employer/
    │   ├── dashboard.html     # Employer dashboard
    │   ├── post_job.html      # Post new job
    │   ├── edit_job.html      # Edit job
    │   └── applications.html  # View applications
    └── jobseeker/
        ├── dashboard.html     # Jobseeker dashboard
        ├── jobs.html          # Browse jobs
        ├── job_details.html   # Job details
        ├── apply.html         # Apply for job
        ├── applications.html  # Application history
        └── profile.html       # Profile management
```

## Installation

1. **Clone or download the project**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database and create admin user**
   ```bash
   python init_db.py
   ```
   
   Default admin credentials:
   - Email: admin@jobportal.com
   - Password: admin123

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and go to: http://127.0.0.1:5000

## Usage

### First Time Setup

1. Start the application
2. Login as admin using the default credentials
3. Change the admin password (recommended)
4. Users can register as Employer or Jobseeker

### As an Employer

1. Register an account selecting "Employer" role
2. Login with your credentials
3. Post job openings from the dashboard
4. View and manage applications

### As a Jobseeker

1. Register an account selecting "Jobseeker" role
2. Login with your credentials
3. Complete your profile
4. Browse jobs and apply
5. Track your applications

## Features Highlights

### Responsive Design
- Mobile-first approach using Bootstrap 5
- Collapsible sidebar navigation
- Touch-friendly interface
- Responsive tables and cards

### Sidebar Navigation
- Collapses to show only icons
- Expands on hover to show labels
- Mobile toggle button
- Role-specific menu items

### Security
- Password hashing using Werkzeug
- Role-based access control
- Session management with Flask-Login
- Protected routes

## Database Schema

### User
- id, username, email, password_hash, role, created_at

### JobseekerProfile
- id, user_id, full_name, phone, education, experience, skills, resume_url

### Job
- id, title, description, requirements, location, salary, job_type, employer_id, created_at, status

### Application
- id, job_id, jobseeker_id, cover_letter, status, applied_at

## Customization

### Change Secret Key
Edit `app.py` and change the SECRET_KEY:
```python
app.config['SECRET_KEY'] = 'your-new-secret-key'
```

### Modify Styles
Edit `static/css/style.css` to customize colors and layout

### Add More Features
Extend the models in `models.py` and add routes in `routes.py`

## Development

To run in development mode:
```bash
python app.py
```

For production deployment, use a WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## Troubleshooting

**Database not created:**
- Run `python init_db.py` to initialize the database

**Can't login:**
- Ensure you've created the admin user
- Check credentials are correct
- Clear browser cache and try again

**Styles not loading:**
- Check that static files are in the correct folder
- Clear browser cache
- Verify file paths in templates

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please create an issue in the repository.
