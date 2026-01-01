# Quick Start Guide - Job Portal Application

## Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Initialize Database
```bash
python init_db.py
```

This will create:
- SQLite database (jobportal.db)
- Admin user with credentials:
  - Email: admin@jobportal.com
  - Password: admin123

## Step 3: Run the Application
```bash
python app.py
```

## Step 4: Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## Default Credentials

### Admin
- Email: admin@jobportal.com
- Password: admin123

### Test Users
You can register new users as:
- **Employer**: To post jobs and view applications
- **Jobseeker**: To browse and apply for jobs

## Testing the Application

### Test as Admin:
1. Login with admin credentials
2. View dashboard statistics
3. Switch between Daily/Weekly/Monthly/Yearly views
4. Navigate to Manage Jobs, Employers, Jobseekers

### Test as Employer:
1. Register a new employer account
2. Login and post a job
3. Edit or delete posted jobs
4. View applications (after jobseekers apply)

### Test as Jobseeker:
1. Register a new jobseeker account
2. Complete your profile
3. Browse available jobs
4. Apply for jobs with a cover letter
5. View your application history

