import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'emp_project.settings')
django.setup()

from employees.models import Employee, Attendance

attendance_data = []

# July 1
for i in range(1, 51):
    attendance_data.append((i, '2024-07-01', '09:00:00', '17:30:00'))

# July 2
for i in range(1, 51):
    attendance_data.append((i, '2024-07-02', '09:05:00', '17:35:00'))

# July 3
for i in range(1, 51):
    attendance_data.append((i, '2024-07-03', '08:55:00', '17:25:00'))

# July 4
for i in range(1, 51):
    attendance_data.append((i, '2024-07-04', '09:10:00', '17:40:00'))

created = 0
skipped = 0

for emp_id, date, check_in, check_out in attendance_data:
    try:
        emp = Employee.objects.get(employee_id=emp_id)
        obj, created_now = Attendance.objects.get_or_create(
            employee=emp,
            date=date,
            defaults={'check_in': check_in, 'check_out': check_out}
        )
        if created_now:
            created += 1
        else:
            skipped += 1
    except Exception as e:
        print(f"Error for emp {emp_id}: {e}")

print(f"\n✅ Done! {created} records created, {skipped} already existed.")