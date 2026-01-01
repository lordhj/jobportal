from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from database import db
from models import User, Job, Application, JobseekerProfile
from functools import wraps
from datetime import datetime, timedelta
from sqlalchemy import func

def register_routes(app):
    # Decorator for role-based access control
    def role_required(role):
        def decorator(f):
            @wraps(f)
            def decorated_function(*args, **kwargs):
                if not current_user.is_authenticated or current_user.role != role:
                    flash('Access denied. You do not have permission to view this page.', 'danger')
                    return redirect(url_for('login'))
                return f(*args, **kwargs)
            return decorated_function
        return decorator

    # Home and Authentication Routes
    @app.route('/')
    def index():
        if current_user.is_authenticated:
            if current_user.role == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif current_user.role == 'employer':
                return redirect(url_for('employer_dashboard'))
            else:
                return redirect(url_for('jobseeker_dashboard'))
        return render_template('index.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('index'))
        
        if request.method == 'POST':
            email = request.form.get('email')
            password = request.form.get('password')
            user = User.query.filter_by(email=email).first()
            
            if user and user.check_password(password):
                login_user(user)
                flash('Login successful!', 'success')
                return redirect(url_for('index'))
            else:
                flash('Invalid email or password', 'danger')
        
        return render_template('login.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for('index'))
        
        if request.method == 'POST':
            username = request.form.get('username')
            email = request.form.get('email')
            password = request.form.get('password')
            role = request.form.get('role')
            
            if User.query.filter_by(email=email).first():
                flash('Email already registered', 'danger')
                return redirect(url_for('register'))
            
            if User.query.filter_by(username=username).first():
                flash('Username already taken', 'danger')
                return redirect(url_for('register'))
            
            user = User(username=username, email=email, role=role)
            user.set_password(password)
            db.session.add(user)
            
            # Create profile for jobseekers
            if role == 'jobseeker':
                profile = JobseekerProfile(user_id=user.id)
                db.session.add(profile)
            
            db.session.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        
        return render_template('register.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('You have been logged out.', 'info')
        return redirect(url_for('index'))

    # Admin Routes
    @app.route('/admin/dashboard')
    @login_required
    @role_required('admin')
    def admin_dashboard():
        period = request.args.get('period', 'daily')
        
        # Calculate date range based on period
        now = datetime.utcnow()
        if period == 'daily':
            start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
        elif period == 'weekly':
            start_date = now - timedelta(days=7)
        elif period == 'monthly':
            start_date = now - timedelta(days=30)
        else:  # yearly
            start_date = now - timedelta(days=365)
        
        # Get statistics
        total_jobs = Job.query.filter(Job.created_at >= start_date).count()
        total_employers = User.query.filter(User.role == 'employer', User.created_at >= start_date).count()
        total_jobseekers = User.query.filter(User.role == 'jobseeker', User.created_at >= start_date).count()
        total_applications = Application.query.filter(Application.applied_at >= start_date).count()
        
        return render_template('admin/dashboard.html', 
                             total_jobs=total_jobs,
                             total_employers=total_employers,
                             total_jobseekers=total_jobseekers,
                             total_applications=total_applications,
                             period=period)

    @app.route('/admin/jobs')
    @login_required
    @role_required('admin')
    def admin_jobs():
        jobs = Job.query.order_by(Job.created_at.desc()).all()
        return render_template('admin/jobs.html', jobs=jobs)

    @app.route('/admin/job/<int:job_id>/delete', methods=['POST'])
    @login_required
    @role_required('admin')
    def admin_delete_job(job_id):
        job = Job.query.get_or_404(job_id)
        db.session.delete(job)
        db.session.commit()
        flash('Job deleted successfully', 'success')
        return redirect(url_for('admin_jobs'))

    @app.route('/admin/employers')
    @login_required
    @role_required('admin')
    def admin_employers():
        employers = User.query.filter_by(role='employer').all()
        return render_template('admin/employers.html', employers=employers)

    @app.route('/admin/jobseekers')
    @login_required
    @role_required('admin')
    def admin_jobseekers():
        jobseekers = User.query.filter_by(role='jobseeker').all()
        return render_template('admin/jobseekers.html', jobseekers=jobseekers)

    # Employer Routes
    @app.route('/employer/dashboard')
    @login_required
    @role_required('employer')
    def employer_dashboard():
        jobs = Job.query.filter_by(employer_id=current_user.id).order_by(Job.created_at.desc()).all()
        total_jobs = len(jobs)
        total_applications = Application.query.join(Job).filter(Job.employer_id == current_user.id).count()
        return render_template('employer/dashboard.html', jobs=jobs, total_jobs=total_jobs, total_applications=total_applications)

    @app.route('/employer/post-job', methods=['GET', 'POST'])
    @login_required
    @role_required('employer')
    def post_job():
        if request.method == 'POST':
            job = Job(
                title=request.form.get('title'),
                description=request.form.get('description'),
                requirements=request.form.get('requirements'),
                location=request.form.get('location'),
                salary=request.form.get('salary'),
                job_type=request.form.get('job_type'),
                employer_id=current_user.id
            )
            db.session.add(job)
            db.session.commit()
            flash('Job posted successfully!', 'success')
            return redirect(url_for('employer_dashboard'))
        
        return render_template('employer/post_job.html')

    @app.route('/employer/job/<int:job_id>/applications')
    @login_required
    @role_required('employer')
    def job_applications(job_id):
        job = Job.query.get_or_404(job_id)
        if job.employer_id != current_user.id:
            flash('Access denied', 'danger')
            return redirect(url_for('employer_dashboard'))
        
        applications = Application.query.filter_by(job_id=job_id).order_by(Application.applied_at.desc()).all()
        return render_template('employer/applications.html', job=job, applications=applications)

    @app.route('/employer/job/<int:job_id>/edit', methods=['GET', 'POST'])
    @login_required
    @role_required('employer')
    def edit_job(job_id):
        job = Job.query.get_or_404(job_id)
        if job.employer_id != current_user.id:
            flash('Access denied', 'danger')
            return redirect(url_for('employer_dashboard'))
        
        if request.method == 'POST':
            job.title = request.form.get('title')
            job.description = request.form.get('description')
            job.requirements = request.form.get('requirements')
            job.location = request.form.get('location')
            job.salary = request.form.get('salary')
            job.job_type = request.form.get('job_type')
            db.session.commit()
            flash('Job updated successfully!', 'success')
            return redirect(url_for('employer_dashboard'))
        
        return render_template('employer/edit_job.html', job=job)

    @app.route('/employer/job/<int:job_id>/delete', methods=['POST'])
    @login_required
    @role_required('employer')
    def delete_job(job_id):
        job = Job.query.get_or_404(job_id)
        if job.employer_id != current_user.id:
            flash('Access denied', 'danger')
            return redirect(url_for('employer_dashboard'))
        
        db.session.delete(job)
        db.session.commit()
        flash('Job deleted successfully', 'success')
        return redirect(url_for('employer_dashboard'))

    # Jobseeker Routes
    @app.route('/jobseeker/dashboard')
    @login_required
    @role_required('jobseeker')
    def jobseeker_dashboard():
        jobs = Job.query.filter_by(status='active').order_by(Job.created_at.desc()).limit(10).all()
        applications_count = Application.query.filter_by(jobseeker_id=current_user.id).count()
        return render_template('jobseeker/dashboard.html', jobs=jobs, applications_count=applications_count)

    @app.route('/jobseeker/jobs')
    @login_required
    @role_required('jobseeker')
    def browse_jobs():
        jobs = Job.query.filter_by(status='active').order_by(Job.created_at.desc()).all()
        return render_template('jobseeker/jobs.html', jobs=jobs)

    @app.route('/jobseeker/job/<int:job_id>')
    @login_required
    @role_required('jobseeker')
    def job_details(job_id):
        job = Job.query.get_or_404(job_id)
        has_applied = Application.query.filter_by(job_id=job_id, jobseeker_id=current_user.id).first() is not None
        return render_template('jobseeker/job_details.html', job=job, has_applied=has_applied)

    @app.route('/jobseeker/job/<int:job_id>/apply', methods=['GET', 'POST'])
    @login_required
    @role_required('jobseeker')
    def apply_job(job_id):
        job = Job.query.get_or_404(job_id)
        
        # Check if already applied
        existing_application = Application.query.filter_by(job_id=job_id, jobseeker_id=current_user.id).first()
        if existing_application:
            flash('You have already applied for this job', 'warning')
            return redirect(url_for('job_details', job_id=job_id))
        
        if request.method == 'POST':
            application = Application(
                job_id=job_id,
                jobseeker_id=current_user.id,
                cover_letter=request.form.get('cover_letter')
            )
            db.session.add(application)
            db.session.commit()
            flash('Application submitted successfully!', 'success')
            return redirect(url_for('my_applications'))
        
        return render_template('jobseeker/apply.html', job=job)

    @app.route('/jobseeker/applications')
    @login_required
    @role_required('jobseeker')
    def my_applications():
        applications = Application.query.filter_by(jobseeker_id=current_user.id).order_by(Application.applied_at.desc()).all()
        return render_template('jobseeker/applications.html', applications=applications)

    @app.route('/jobseeker/profile', methods=['GET', 'POST'])
    @login_required
    @role_required('jobseeker')
    def profile():
        profile = JobseekerProfile.query.filter_by(user_id=current_user.id).first()
        if not profile:
            profile = JobseekerProfile(user_id=current_user.id)
            db.session.add(profile)
            db.session.commit()
        
        if request.method == 'POST':
            profile.full_name = request.form.get('full_name')
            profile.phone = request.form.get('phone')
            profile.education = request.form.get('education')
            profile.experience = request.form.get('experience')
            profile.skills = request.form.get('skills')
            db.session.commit()
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('profile'))
        
        return render_template('jobseeker/profile.html', profile=profile)
