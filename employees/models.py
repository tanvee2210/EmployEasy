from django.db import models


class Department(models.Model):
    department_id = models.AutoField(primary_key=True)
    department_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.department_name

    class Meta:
        db_table = 'Departments'


class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    hire_date = models.DateField(blank=True, null=True)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True, blank=True,
        db_column='department_id'
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'Employees'


class Project(models.Model):
    project_id = models.AutoField(primary_key=True)
    project_name = models.CharField(max_length=100)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.project_name

    class Meta:
        db_table = 'Projects'


class EmployeeProject(models.Model):
    employee_project_id = models.AutoField(primary_key=True)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, db_column='employee_id')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, db_column='project_id')
    assigned_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.employee.name} → {self.project.project_name}"

    class Meta:
        db_table = 'Employee_Project'
        unique_together = ('employee', 'project')


class Attendance(models.Model):
    attendance_id = models.AutoField(primary_key=True)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, db_column='employee_id')
    date = models.DateField()
    check_in = models.TimeField(blank=True, null=True)
    check_out = models.TimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.employee.name} - {self.date}"

    class Meta:
        db_table = 'Attendance'


class Salary(models.Model):
    salary_id = models.AutoField(primary_key=True)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, db_column='employee_id')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    pay_date = models.DateField()

    def __str__(self):
        return f"{self.employee.name} - ₹{self.amount}"

    class Meta:
        db_table = 'Salary'


class LeaveRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    leave_id = models.AutoField(primary_key=True)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, db_column='employee_id')
    leave_type = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.employee.name} - {self.leave_type}"

    class Meta:
        db_table = 'Leave_Request'


class Feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE,
        related_name='feedbacks_received', db_column='employee_id'
    )
    manager = models.ForeignKey(
        Employee, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='feedbacks_given', db_column='manager_id'
    )
    comments = models.TextField(blank=True, null=True)
    rating = models.IntegerField(blank=True, null=True)
    feedback_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"Feedback for {self.employee.name} - Rating: {self.rating}"

    class Meta:
        db_table = 'Feedback'