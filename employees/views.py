from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Avg
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Employee, Department, Project, EmployeeProject, Attendance, Salary, LeaveRequest, Feedback

def get_employee_from_user(user):
    try:
        return Employee.objects.get(email=user.username)
    except Employee.DoesNotExist:
        return None


# ─── AUTH ─────────────────────────────────────────────────────────────────────

def landing_view(request):
    """Render the public Employeasy landing page."""
    return render(request, 'employees/landing.html')


def register_view(request):
    """Register a new employee user account and sign them in."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    departments = Department.objects.all().order_by('department_name')
    form_data = {}
    error = None

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone', '').strip()
        dept_id = request.POST.get('department') or ''
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        form_data = {
            'name': name,
            'email': email,
            'phone': phone,
            'department': dept_id,
        }

        if not name or not email or not password or not confirm_password:
            error = 'Please fill in all required fields.'
        elif password != confirm_password:
            error = 'Passwords do not match.'
        elif len(password) < 6:
            error = 'Password must be at least 6 characters long.'
        elif User.objects.filter(username__iexact=email).exists() or Employee.objects.filter(email__iexact=email).exists():
            error = 'An account with this email already exists. Please sign in instead.'
        else:
            dept = Department.objects.filter(pk=dept_id).first() if dept_id else None
            Employee.objects.create(
                name=name,
                email=email,
                phone=phone or None,
                hire_date=timezone.localdate(),
                department=dept,
            )
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                is_staff=False,
            )
            login(request, user)
            messages.success(request, f'Welcome to Employeasy, {name}! Your account has been created.')
            return redirect('dashboard')

    return render(request, 'employees/register.html', {
        'departments': departments,
        'form_data': form_data,
        'error': error,
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'employees/login.html')


def logout_view(request):
    auth_logout(request)
    return redirect('login')


# ─── DASHBOARD ────────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    if not request.user.is_staff:
        emp = get_employee_from_user(request.user)
        projects = EmployeeProject.objects.filter(employee=emp).select_related('project') if emp else []
        return render(request, 'employees/emp_dashboard.html', {'emp': emp, 'projects': projects})
    context = {
        'total_employees': Employee.objects.count(),
        'total_departments': Department.objects.count(),
        'total_projects': Project.objects.count(),
        'pending_leaves': LeaveRequest.objects.filter(status='Pending').count(),
        'recent_employees': Employee.objects.select_related('department').order_by('-hire_date')[:5],
        'recent_leaves': LeaveRequest.objects.select_related('employee').order_by('-leave_id')[:5],
        'dept_stats': Department.objects.annotate(emp_count=Count('employee')),
    }
    return render(request, 'employees/dashboard.html', context)


# ─── EMPLOYEES ────────────────────────────────────────────────────────────────

@login_required
def employee_list(request):
    q = request.GET.get('q', '')
    dept_filter = request.GET.get('dept', '')
    employees = Employee.objects.select_related('department').all()
    if q:
        employees = employees.filter(name__icontains=q)
    if dept_filter:
        employees = employees.filter(department__department_id=dept_filter)
    departments = Department.objects.all()
    return render(request, 'employees/employee_list.html', {
        'employees': employees, 'departments': departments,
        'q': q, 'dept_filter': dept_filter
    })


@login_required
def employee_detail(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    projects = EmployeeProject.objects.filter(employee=emp).select_related('project')
    attendance = Attendance.objects.filter(employee=emp).order_by('-date')[:10]
    salary = Salary.objects.filter(employee=emp).order_by('-pay_date')
    leaves = LeaveRequest.objects.filter(employee=emp).order_by('-leave_id')
    feedbacks = Feedback.objects.filter(employee=emp).select_related('manager').order_by('-feedback_date')
    return render(request, 'employees/employee_detail.html', {
        'emp': emp, 'projects': projects, 'attendance': attendance,
        'salary': salary, 'leaves': leaves, 'feedbacks': feedbacks
    })


@login_required
def employee_add(request):
    departments = Department.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        hire_date = request.POST.get('hire_date') or None
        dept_id = request.POST.get('department') or None
        dept = Department.objects.filter(pk=dept_id).first() if dept_id else None

        if Employee.objects.filter(email=email).exists():
            messages.error(request, 'An employee with this email already exists.')
        else:
            # Create employee record
            emp = Employee.objects.create(
                name=name, email=email, phone=phone,
                hire_date=hire_date, department=dept
            )

            # Automatically create Django login account
            if not User.objects.filter(username=email).exists():
                User.objects.create_user(
                    username=email,
                    password=phone,
                    is_staff=False
                )
                messages.success(request, f'Employee "{name}" added! Login: {email} / {phone}')
            else:
                messages.success(request, f'Employee "{name}" added successfully!')

            return redirect('employee_list')

    return render(request, 'employees/employee_form.html', {'departments': departments, 'action': 'Add'})


@login_required
def employee_edit(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    departments = Department.objects.all()
    if request.method == 'POST':
        old_email = emp.email
        emp.name = request.POST.get('name')
        emp.email = request.POST.get('email')
        emp.phone = request.POST.get('phone')
        emp.hire_date = request.POST.get('hire_date') or None
        dept_id = request.POST.get('department') or None
        emp.department = Department.objects.filter(pk=dept_id).first() if dept_id else None
        emp.save()

        # Update Django login if email changed
        if old_email != emp.email:
            user = User.objects.filter(username=old_email).first()
            if user:
                user.username = emp.email
                user.save()

        # Update password if phone changed
        user = User.objects.filter(username=emp.email).first()
        if user and emp.phone:
            user.set_password(emp.phone)
            user.save()

        messages.success(request, 'Employee updated successfully!')
        return redirect('employee_detail', pk=emp.pk)
    return render(request, 'employees/employee_form.html', {
        'emp': emp, 'departments': departments, 'action': 'Edit'
    })


@login_required
def employee_delete(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        # Also delete the Django login account
        User.objects.filter(username=emp.email).delete()
        emp.delete()
        messages.success(request, 'Employee and their login account deleted.')
        return redirect('employee_list')
    return render(request, 'employees/confirm_delete.html', {'obj': emp, 'type': 'Employee'})


# ─── DEPARTMENTS ──────────────────────────────────────────────────────────────

@login_required
def department_list(request):
    depts = Department.objects.annotate(emp_count=Count('employee'))
    return render(request, 'employees/department_list.html', {'depts': depts})


@login_required
def department_add(request):
    if request.method == 'POST':
        name = request.POST.get('department_name')
        location = request.POST.get('location')
        Department.objects.create(department_name=name, location=location)
        messages.success(request, 'Department added!')
        return redirect('department_list')
    return render(request, 'employees/department_form.html')


# ─── PROJECTS ─────────────────────────────────────────────────────────────────

@login_required
def project_list(request):
    projects = Project.objects.annotate(emp_count=Count('employeeproject'))
    return render(request, 'employees/project_list.html', {'projects': projects})


@login_required
def project_add(request):
    if request.method == 'POST':
        Project.objects.create(
            project_name=request.POST.get('project_name'),
            start_date=request.POST.get('start_date') or None,
            end_date=request.POST.get('end_date') or None,
        )
        messages.success(request, 'Project added!')
        return redirect('project_list')
    return render(request, 'employees/project_form.html')


# ─── EMPLOYEE PROJECTS ────────────────────────────────────────────────────────

@login_required
def employee_project_list(request):
    assignments = EmployeeProject.objects.select_related('employee', 'project').order_by('-assigned_date')
    return render(request, 'employees/employee_project_list.html', {'assignments': assignments})


@login_required
def employee_project_add(request):
    employees = Employee.objects.all()
    projects = Project.objects.all()
    if request.method == 'POST':
        emp_id = request.POST.get('employee')
        proj_id = request.POST.get('project')
        assigned_date = request.POST.get('assigned_date') or None
        if EmployeeProject.objects.filter(employee_id=emp_id, project_id=proj_id).exists():
            messages.error(request, 'This employee is already assigned to that project.')
        else:
            EmployeeProject.objects.create(
                employee_id=emp_id, project_id=proj_id, assigned_date=assigned_date
            )
            messages.success(request, 'Assignment added!')
            return redirect('employee_project_list')
    return render(request, 'employees/employee_project_form.html', {
        'employees': employees, 'projects': projects
    })


# ─── ATTENDANCE ───────────────────────────────────────────────────────────────

@login_required
def attendance_list(request):
    emp_filter = request.GET.get('emp', '')
    date_filter = request.GET.get('date', '')
    records = Attendance.objects.select_related('employee').order_by('-date')
    if emp_filter:
        records = records.filter(employee__name__icontains=emp_filter)
    if date_filter:
        records = records.filter(date=date_filter)
    return render(request, 'employees/attendance_list.html', {
        'records': records, 'emp_filter': emp_filter, 'date_filter': date_filter
    })


@login_required
def attendance_add(request):
    employees = Employee.objects.all()
    if request.method == 'POST':
        Attendance.objects.create(
            employee_id=request.POST.get('employee'),
            date=request.POST.get('date'),
            check_in=request.POST.get('check_in') or None,
            check_out=request.POST.get('check_out') or None,
        )
        messages.success(request, 'Attendance record added!')
        return redirect('attendance_list')
    return render(request, 'employees/attendance_form.html', {'employees': employees})


# ─── SALARY ───────────────────────────────────────────────────────────────────

@login_required
def salary_list(request):
    records = Salary.objects.select_related('employee').order_by('-pay_date')
    return render(request, 'employees/salary_list.html', {'records': records})


@login_required
def salary_add(request):
    employees = Employee.objects.all()
    if request.method == 'POST':
        Salary.objects.create(
            employee_id=request.POST.get('employee'),
            amount=request.POST.get('amount'),
            pay_date=request.POST.get('pay_date'),
        )
        messages.success(request, 'Salary record added!')
        return redirect('salary_list')
    return render(request, 'employees/salary_form.html', {'employees': employees})


# ─── LEAVE ────────────────────────────────────────────────────────────────────

@login_required
def leave_list(request):
    status_filter = request.GET.get('status', '')
    records = LeaveRequest.objects.select_related('employee').order_by('-leave_id')
    if status_filter:
        records = records.filter(status=status_filter)
    return render(request, 'employees/leave_list.html', {
        'records': records, 'status_filter': status_filter
    })


@login_required
def leave_add(request):
    employees = Employee.objects.all()
    if request.method == 'POST':
        LeaveRequest.objects.create(
            employee_id=request.POST.get('employee'),
            leave_type=request.POST.get('leave_type'),
            start_date=request.POST.get('start_date'),
            end_date=request.POST.get('end_date'),
            status=request.POST.get('status', 'Pending'),
        )
        messages.success(request, 'Leave request submitted!')
        return redirect('leave_list')
    return render(request, 'employees/leave_form.html', {'employees': employees})


@login_required
def leave_update_status(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if request.method == 'POST':
        leave.status = request.POST.get('status')
        leave.save()
        messages.success(request, 'Leave status updated!')
    return redirect('leave_list')


# ─── FEEDBACK ─────────────────────────────────────────────────────────────────

@login_required
def feedback_list(request):
    records = Feedback.objects.select_related('employee', 'manager').order_by('-feedback_date')
    return render(request, 'employees/feedback_list.html', {'records': records})


@login_required
def feedback_add(request):
    employees = Employee.objects.all()
    if request.method == 'POST':
        Feedback.objects.create(
            employee_id=request.POST.get('employee'),
            manager_id=request.POST.get('manager') or None,
            comments=request.POST.get('comments'),
            rating=request.POST.get('rating') or None,
            feedback_date=request.POST.get('feedback_date') or None,
        )
        messages.success(request, 'Feedback added!')
        return redirect('feedback_list')
    return render(request, 'employees/feedback_form.html', {'employees': employees})


# ─── EMPLOYEE SELF-SERVICE ────────────────────────────────────────────────────

@login_required
def my_profile(request):
    emp = get_employee_from_user(request.user)
    if not emp:
        messages.error(request, 'No employee profile linked to your account.')
        return redirect('dashboard')
    projects = EmployeeProject.objects.filter(employee=emp).select_related('project')
    return render(request, 'employees/my_profile.html', {'emp': emp, 'projects': projects})


@login_required
def my_attendance(request):
    emp = get_employee_from_user(request.user)
    if not emp:
        return redirect('dashboard')
    records = Attendance.objects.filter(employee=emp).order_by('-date')
    return render(request, 'employees/my_attendance.html', {'records': records, 'emp': emp})


@login_required
def my_salary(request):
    emp = get_employee_from_user(request.user)
    if not emp:
        return redirect('dashboard')
    records = Salary.objects.filter(employee=emp).order_by('-pay_date')
    return render(request, 'employees/my_salary.html', {'records': records, 'emp': emp})


@login_required
def my_leave(request):
    emp = get_employee_from_user(request.user)
    if not emp:
        return redirect('dashboard')
    if request.method == 'POST':
        LeaveRequest.objects.create(
            employee=emp,
            leave_type=request.POST.get('leave_type'),
            start_date=request.POST.get('start_date'),
            end_date=request.POST.get('end_date'),
            status='Pending',
        )
        messages.success(request, 'Leave request submitted successfully!')
        return redirect('my_leave')
    records = LeaveRequest.objects.filter(employee=emp).order_by('-leave_id')
    return render(request, 'employees/my_leave.html', {'records': records, 'emp': emp})


@login_required
def my_feedback(request):
    emp = get_employee_from_user(request.user)
    if not emp:
        return redirect('dashboard')
    if request.method == 'POST':
        manager_id = request.POST.get('manager') or None
        Feedback.objects.create(
            employee=emp,
            manager_id=manager_id,
            comments=request.POST.get('comments'),
            rating=request.POST.get('rating') or None,
            feedback_date=request.POST.get('feedback_date') or None,
        )
        messages.success(request, 'Feedback submitted!')
        return redirect('my_feedback')
    records = Feedback.objects.filter(employee=emp).select_related('manager').order_by('-feedback_date')
    managers = Employee.objects.exclude(employee_id=emp.employee_id)
    return render(request, 'employees/my_feedback.html', {
        'records': records, 'emp': emp, 'managers': managers
    })