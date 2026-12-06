import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'emp_project.settings')
django.setup()

from django.contrib.auth.models import User
from employees.models import Employee

created, skipped = 0, 0
for emp in Employee.objects.all():
    username = emp.email
    password = emp.phone
    if not User.objects.filter(username=username).exists():
        User.objects.create_user(username=username, password=password, is_staff=False)
        created += 1
        print(f"✅ {emp.name} → {username} / {password}")
    else:
        skipped += 1

print(f"\n🎉 Done! {created} created, {skipped} skipped.")