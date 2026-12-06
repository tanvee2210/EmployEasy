import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'emp_project.settings')
django.setup()

from employees.models import Department, Employee, Project, EmployeeProject, Attendance, Salary, LeaveRequest, Feedback

# Departments
depts = [
    ('Human Resources', 'Hyderabad'), ('Information Technology', 'Bangalore'),
    ('Finance', 'Mumbai'), ('Marketing', 'Delhi'), ('Operations', 'Chennai'),
]
for name, loc in depts:
    Department.objects.get_or_create(department_name=name, defaults={'location': loc})
print("✅ Departments loaded")

# Employees
emp_data = [
    ('Aarav Sharma','aarav@gmail.com','9000000001','2022-01-10',1),
    ('Vivaan Reddy','vivaan@gmail.com','9000000002','2022-02-12',2),
    ('Aditya Kumar','aditya@gmail.com','9000000003','2022-03-15',3),
    ('Arjun Patel','arjun@gmail.com','9000000004','2022-04-20',4),
    ('Sai Kiran','saikiran@gmail.com','9000000005','2022-05-18',5),
    ('Rohan Gupta','rohan@gmail.com','9000000006','2022-06-11',1),
    ('Krishna Verma','krishna@gmail.com','9000000007','2022-07-22',2),
    ('Rahul Singh','rahul@gmail.com','9000000008','2022-08-09',3),
    ('Karthik Nair','karthik@gmail.com','9000000009','2022-09-17',4),
    ('Manish Yadav','manish@gmail.com','9000000010','2022-10-05',5),
    ('Ananya Sharma','ananya@gmail.com','9000000011','2023-01-14',1),
    ('Sneha Reddy','sneha@gmail.com','9000000012','2023-02-19',2),
    ('Pooja Singh','pooja@gmail.com','9000000013','2023-03-10',3),
    ('Neha Gupta','neha@gmail.com','9000000014','2023-04-25',4),
    ('Priya Nair','priya@gmail.com','9000000015','2023-05-30',5),
    ('Meera Iyer','meera@gmail.com','9000000016','2023-06-11',1),
    ('Kavya Sharma','kavya@gmail.com','9000000017','2023-07-13',2),
    ('Divya Patel','divya@gmail.com','9000000018','2023-08-07',3),
    ('Ritika Verma','ritika@gmail.com','9000000019','2023-09-12',4),
    ('Aishwarya Rao','aishwarya@gmail.com','9000000020','2023-10-28',5),
    ('Vikram Reddy','vikram@gmail.com','9000000021','2023-11-02',1),
    ('Sandeep Kumar','sandeep@gmail.com','9000000022','2023-11-15',2),
    ('Harsha Vardhan','harsha@gmail.com','9000000023','2023-11-19',3),
    ('Naveen Chandra','naveen@gmail.com','9000000024','2023-12-03',4),
    ('Praveen Reddy','praveen@gmail.com','9000000025','2023-12-18',5),
    ('Ajay Sharma','ajay@gmail.com','9000000026','2024-01-06',1),
    ('Deepak Kumar','deepak@gmail.com','9000000027','2024-01-21',2),
    ('Tarun Patel','tarun@gmail.com','9000000028','2024-02-14',3),
    ('Suresh Nair','suresh@gmail.com','9000000029','2024-02-27',4),
    ('Ramesh Gupta','ramesh@gmail.com','9000000030','2024-03-08',5),
    ('Lakshmi Devi','lakshmi@gmail.com','9000000031','2024-03-18',1),
    ('Padma Rao','padma@gmail.com','9000000032','2024-03-29',2),
    ('Sita Sharma','sita@gmail.com','9000000033','2024-04-10',3),
    ('Radha Reddy','radha@gmail.com','9000000034','2024-04-25',4),
    ('Geetha Nair','geetha@gmail.com','9000000035','2024-05-04',5),
    ('Bhavana Patel','bhavana@gmail.com','9000000036','2024-05-19',1),
    ('Shreya Gupta','shreya@gmail.com','9000000037','2024-06-02',2),
    ('Tanvi Sharma','tanvi@gmail.com','9000000038','2024-06-17',3),
    ('Ishita Verma','ishita@gmail.com','9000000039','2024-06-28',4),
    ('Nisha Kapoor','nisha@gmail.com','9000000040','2024-07-09',5),
    ('Arvind Kumar','arvind@gmail.com','9000000041','2024-07-20',1),
    ('Mahesh Reddy','mahesh@gmail.com','9000000042','2024-08-05',2),
    ('Gopal Krishna','gopal@gmail.com','9000000043','2024-08-18',3),
    ('Ravi Teja','ravi@gmail.com','9000000044','2024-09-01',4),
    ('Naresh Kumar','naresh@gmail.com','9000000045','2024-09-14',5),
    ('Kiran Kumar','kiran@gmail.com','9000000046','2024-09-25',1),
    ('Vamsi Krishna','vamsi@gmail.com','9000000047','2024-10-03',2),
    ('Chaitanya Reddy','chaitanya@gmail.com','9000000048','2024-10-17',3),
    ('Pavan Kumar','pavan@gmail.com','9000000049','2024-11-06',4),
    ('Srinivas Rao','srinivas@gmail.com','9000000050','2024-11-20',5),
]
for name, email, phone, hdate, dept_id in emp_data:
    dept = Department.objects.get(department_id=dept_id)
    Employee.objects.get_or_create(email=email, defaults={
        'name': name, 'phone': phone, 'hire_date': hdate, 'department': dept
    })
print("✅ Employees loaded")

# Projects
proj_data = [
    ('Website Development','2024-01-10','2024-06-30'),
    ('Mobile Application','2024-02-15','2024-08-20'),
    ('Employee Management System','2024-03-01','2024-07-15'),
    ('Customer Relationship System','2024-03-20','2024-09-30'),
    ('Cloud Migration Project','2024-04-10','2024-10-25'),
    ('E-Commerce Platform','2024-05-05','2024-11-15'),
    ('Data Analytics Dashboard','2024-06-01','2024-12-01'),
    ('AI Chatbot Development','2024-06-18','2024-12-20'),
    ('Cybersecurity Enhancement','2024-07-05','2025-01-30'),
    ('ERP System Implementation','2024-07-25','2025-03-10'),
]
for pname, sd, ed in proj_data:
    Project.objects.get_or_create(project_name=pname, defaults={'start_date': sd, 'end_date': ed})
print("✅ Projects loaded")

# Employee-Project Assignments
assignments = [
    (1,1,'2024-01-12'),(2,1,'2024-01-12'),(3,1,'2024-01-13'),(4,1,'2024-01-14'),(5,1,'2024-01-14'),
    (6,2,'2024-02-16'),(7,2,'2024-02-16'),(8,2,'2024-02-17'),(9,2,'2024-02-17'),(10,2,'2024-02-18'),
    (11,3,'2024-03-02'),(12,3,'2024-03-02'),(13,3,'2024-03-03'),(14,3,'2024-03-04'),(15,3,'2024-03-04'),
    (16,4,'2024-03-21'),(17,4,'2024-03-21'),(18,4,'2024-03-22'),(19,4,'2024-03-22'),(20,4,'2024-03-23'),
    (21,5,'2024-04-11'),(22,5,'2024-04-11'),(23,5,'2024-04-12'),(24,5,'2024-04-12'),(25,5,'2024-04-13'),
    (26,6,'2024-05-06'),(27,6,'2024-05-06'),(28,6,'2024-05-07'),(29,6,'2024-05-07'),(30,6,'2024-05-08'),
    (31,7,'2024-06-02'),(32,7,'2024-06-02'),(33,7,'2024-06-03'),(34,7,'2024-06-03'),(35,7,'2024-06-04'),
    (36,8,'2024-06-19'),(37,8,'2024-06-19'),(38,8,'2024-06-20'),(39,8,'2024-06-20'),(40,8,'2024-06-21'),
    (41,9,'2024-07-06'),(42,9,'2024-07-06'),(43,9,'2024-07-07'),(44,9,'2024-07-07'),(45,9,'2024-07-08'),
    (46,10,'2024-07-26'),(47,10,'2024-07-26'),(48,10,'2024-07-27'),(49,10,'2024-07-27'),(50,10,'2024-07-28'),
    (1,3,'2024-03-05'),(2,5,'2024-04-14'),(3,7,'2024-06-05'),(4,9,'2024-07-10'),(5,6,'2024-05-09'),
    (6,8,'2024-06-22'),(7,10,'2024-07-29'),(8,4,'2024-03-25'),(9,1,'2024-01-20'),(10,2,'2024-02-20'),
]
for emp_id, proj_id, adate in assignments:
    try:
        emp = Employee.objects.get(employee_id=emp_id)
        proj = Project.objects.get(project_id=proj_id)
        EmployeeProject.objects.get_or_create(employee=emp, project=proj, defaults={'assigned_date': adate})
    except Exception:
        pass
print("✅ Assignments loaded")

# Salary
salary_data = [
    (1,45000,'2024-01-31'),(2,47000,'2024-01-31'),(3,50000,'2024-01-31'),(4,52000,'2024-01-31'),(5,48000,'2024-01-31'),
    (6,46000,'2024-02-29'),(7,51000,'2024-02-29'),(8,49500,'2024-02-29'),(9,53000,'2024-02-29'),(10,55000,'2024-02-29'),
    (11,44000,'2024-03-31'),(12,47000,'2024-03-31'),(13,49000,'2024-03-31'),(14,52000,'2024-03-31'),(15,50000,'2024-03-31'),
    (16,51000,'2024-04-30'),(17,53000,'2024-04-30'),(18,48000,'2024-04-30'),(19,47000,'2024-04-30'),(20,56000,'2024-04-30'),
    (21,45000,'2024-05-31'),(22,47000,'2024-05-31'),(23,52000,'2024-05-31'),(24,54000,'2024-05-31'),(25,50000,'2024-05-31'),
    (26,51000,'2024-06-30'),(27,53000,'2024-06-30'),(28,55000,'2024-06-30'),(29,56000,'2024-06-30'),(30,58000,'2024-06-30'),
    (31,46000,'2024-07-31'),(32,47000,'2024-07-31'),(33,48000,'2024-07-31'),(34,50000,'2024-07-31'),(35,52000,'2024-07-31'),
    (36,54000,'2024-08-31'),(37,56000,'2024-08-31'),(38,58000,'2024-08-31'),(39,60000,'2024-08-31'),(40,62000,'2024-08-31'),
    (41,45000,'2024-09-30'),(42,47000,'2024-09-30'),(43,49000,'2024-09-30'),(44,51000,'2024-09-30'),(45,53000,'2024-09-30'),
    (46,55000,'2024-10-31'),(47,57000,'2024-10-31'),(48,59000,'2024-10-31'),(49,61000,'2024-10-31'),(50,63000,'2024-10-31'),
]
for emp_id, amount, pdate in salary_data:
    try:
        emp = Employee.objects.get(employee_id=emp_id)
        Salary.objects.get_or_create(employee=emp, pay_date=pdate, defaults={'amount': amount})
    except Exception:
        pass
print("✅ Salary loaded")

# Leave Requests
leave_data = [
    (7,'Sick Leave','2024-07-02','2024-07-03','Approved'),
    (14,'Casual Leave','2024-07-05','2024-07-05','Approved'),
    (29,'Medical Leave','2024-07-08','2024-07-10','Pending'),
    (3,'Vacation','2024-07-12','2024-07-15','Approved'),
    (41,'Sick Leave','2024-07-14','2024-07-15','Rejected'),
    (22,'Casual Leave','2024-07-16','2024-07-16','Approved'),
    (35,'Vacation','2024-07-18','2024-07-20','Pending'),
    (11,'Medical Leave','2024-07-21','2024-07-22','Approved'),
    (48,'Sick Leave','2024-07-23','2024-07-24','Approved'),
    (19,'Casual Leave','2024-07-25','2024-07-25','Pending'),
    (5,'Vacation','2024-07-26','2024-07-29','Approved'),
    (27,'Sick Leave','2024-07-30','2024-07-31','Approved'),
    (33,'Medical Leave','2024-08-01','2024-08-03','Pending'),
    (2,'Casual Leave','2024-08-04','2024-08-04','Approved'),
    (45,'Vacation','2024-08-05','2024-08-08','Approved'),
    (18,'Sick Leave','2024-08-09','2024-08-10','Rejected'),
    (39,'Casual Leave','2024-08-11','2024-08-11','Approved'),
    (9,'Medical Leave','2024-08-12','2024-08-14','Pending'),
    (50,'Vacation','2024-08-15','2024-08-18','Approved'),
    (26,'Sick Leave','2024-08-19','2024-08-20','Approved'),
    (13,'Casual Leave','2024-08-21','2024-08-21','Pending'),
    (31,'Vacation','2024-08-22','2024-08-25','Approved'),
    (6,'Medical Leave','2024-08-26','2024-08-27','Approved'),
    (42,'Sick Leave','2024-08-28','2024-08-29','Pending'),
    (16,'Casual Leave','2024-08-30','2024-08-30','Approved'),
]
for emp_id, ltype, sd, ed, status in leave_data:
    try:
        emp = Employee.objects.get(employee_id=emp_id)
        LeaveRequest.objects.get_or_create(employee=emp, start_date=sd, defaults={
            'leave_type': ltype, 'end_date': ed, 'status': status
        })
    except Exception:
        pass
print("✅ Leave requests loaded")

# Feedback
feedback_data = [
    (1,6,'Good teamwork and consistent performance',4,'2024-07-01'),
    (1,7,'Needs improvement in documentation',3,'2024-07-15'),
    (2,6,'Delivers tasks on time',4,'2024-07-02'),
    (2,8,'Communication skills can improve',3,'2024-07-16'),
    (3,7,'Excellent analytical skills',5,'2024-07-03'),
    (3,9,'Work speed can improve',4,'2024-07-17'),
    (4,8,'Responsible and dependable employee',4,'2024-07-04'),
    (4,10,'Needs better code optimization',3,'2024-07-18'),
    (5,9,'Very punctual and dedicated',5,'2024-07-05'),
    (5,6,'Should contribute more ideas in meetings',3,'2024-07-19'),
    (6,10,'Good leadership qualities',4,'2024-07-06'),
    (6,7,'Needs better testing practices',3,'2024-07-20'),
    (7,6,'Strong technical knowledge',5,'2024-07-07'),
    (7,8,'Improve documentation clarity',3,'2024-07-21'),
    (8,7,'Handles pressure well',4,'2024-07-08'),
    (8,9,'Needs better planning',3,'2024-07-22'),
    (9,8,'Creative problem solving',5,'2024-07-09'),
    (9,10,'Needs more focus on deadlines',3,'2024-07-23'),
    (10,9,'Reliable employee',4,'2024-07-10'),
    (10,6,'Improve presentation skills',3,'2024-07-24'),
    (11,7,'Good collaboration with team',4,'2024-07-11'),
    (11,8,'Needs improvement in time management',3,'2024-07-25'),
    (12,8,'Strong technical understanding',5,'2024-07-12'),
    (12,9,'Should participate more in meetings',3,'2024-07-26'),
    (13,9,'Excellent debugging skills',5,'2024-07-13'),
    (13,10,'Needs clearer documentation',3,'2024-07-27'),
    (14,6,'Very supportive team member',4,'2024-07-14'),
    (14,7,'Needs faster task completion',3,'2024-07-28'),
    (15,7,'Consistent performer',4,'2024-07-15'),
    (15,8,'Improve code readability',3,'2024-07-29'),
    (16,8,'Good attention to detail',4,'2024-07-16'),
    (16,9,'Needs more initiative',3,'2024-07-30'),
    (17,9,'Creative thinker',5,'2024-07-17'),
    (17,10,'Needs better documentation habits',3,'2024-07-31'),
    (18,6,'Strong teamwork',4,'2024-08-01'),
    (18,7,'Improve communication clarity',3,'2024-08-15'),
    (19,7,'Dependable and punctual',4,'2024-08-02'),
    (19,8,'Needs more proactive behavior',3,'2024-08-16'),
    (20,8,'Handles multiple tasks well',4,'2024-08-03'),
    (20,9,'Improve attention to detail',3,'2024-08-17'),
    (21,9,'Strong analytical thinking',5,'2024-08-04'),
    (21,10,'Needs better planning',3,'2024-08-18'),
    (22,6,'Very dedicated employee',4,'2024-08-05'),
    (22,7,'Should improve documentation',3,'2024-08-19'),
    (23,7,'Excellent work ethic',5,'2024-08-06'),
    (23,8,'Needs stronger communication',3,'2024-08-20'),
    (24,8,'Good leadership in small tasks',4,'2024-08-07'),
    (24,9,'Needs more initiative',3,'2024-08-21'),
    (25,9,'Great team collaboration',4,'2024-08-08'),
    (25,10,'Improve planning skills',3,'2024-08-22'),
    (26,6,'Strong commitment to tasks',4,'2024-08-09'),
    (26,7,'Needs better time management',3,'2024-08-23'),
    (27,7,'Very reliable employee',4,'2024-08-10'),
    (27,8,'Improve documentation practices',3,'2024-08-24'),
    (28,8,'Excellent technical ability',5,'2024-08-11'),
    (28,9,'Needs more meeting participation',3,'2024-08-25'),
    (29,9,'Creative solutions provider',5,'2024-08-12'),
    (29,10,'Improve focus on deadlines',3,'2024-08-26'),
    (30,6,'Handles responsibilities well',4,'2024-08-13'),
    (30,7,'Needs clearer communication',3,'2024-08-27'),
    (31,7,'Strong problem solving skills',5,'2024-08-14'),
    (31,8,'Needs better documentation',3,'2024-08-28'),
    (32,8,'Consistent work quality',4,'2024-08-15'),
    (32,9,'Improve time management',3,'2024-08-29'),
    (33,9,'Very motivated employee',4,'2024-08-16'),
    (33,10,'Needs faster task completion',3,'2024-08-30'),
    (34,6,'Excellent teamwork',5,'2024-08-17'),
    (34,7,'Improve reporting clarity',3,'2024-08-31'),
    (35,7,'Reliable and hardworking',4,'2024-08-18'),
    (35,8,'Needs stronger planning',3,'2024-09-01'),
    (36,8,'Strong attention to detail',4,'2024-08-19'),
    (36,9,'Improve meeting participation',3,'2024-09-02'),
    (37,9,'Creative thinking',5,'2024-08-20'),
    (37,10,'Needs better communication',3,'2024-09-03'),
    (38,6,'Good team player',4,'2024-08-21'),
    (38,7,'Needs more proactive behavior',3,'2024-09-04'),
    (39,7,'Handles tasks effectively',4,'2024-08-22'),
    (39,8,'Improve documentation',3,'2024-09-05'),
    (40,8,'Strong dedication',5,'2024-08-23'),
    (40,9,'Needs clearer reporting',3,'2024-09-06'),
    (41,9,'Reliable employee',4,'2024-08-24'),
    (41,10,'Improve planning skills',3,'2024-09-07'),
    (42,6,'Strong analytical skills',5,'2024-08-25'),
    (42,7,'Needs faster delivery',3,'2024-09-08'),
    (43,7,'Consistent performer',4,'2024-08-26'),
    (43,8,'Improve communication',3,'2024-09-09'),
    (44,8,'Handles pressure well',4,'2024-08-27'),
    (44,9,'Needs more initiative',3,'2024-09-10'),
    (45,9,'Creative and proactive',5,'2024-08-28'),
    (45,10,'Improve documentation habits',3,'2024-09-11'),
    (46,6,'Strong teamwork',4,'2024-08-29'),
    (46,7,'Needs better time management',3,'2024-09-12'),
    (47,7,'Very reliable employee',4,'2024-08-30'),
    (47,8,'Improve reporting clarity',3,'2024-09-13'),
    (48,8,'Excellent problem solving',5,'2024-08-31'),
    (48,9,'Needs stronger planning',3,'2024-09-14'),
    (49,9,'Great collaboration skills',4,'2024-09-01'),
    (49,10,'Improve communication clarity',3,'2024-09-15'),
    (50,6,'Dedicated and hardworking',4,'2024-09-02'),
    (50,7,'Needs more proactive involvement',3,'2024-09-16'),
]
for emp_id, mgr_id, comments, rating, fdate in feedback_data:
    try:
        emp = Employee.objects.get(employee_id=emp_id)
        mgr = Employee.objects.get(employee_id=mgr_id)
        Feedback.objects.get_or_create(employee=emp, feedback_date=fdate, defaults={
            'manager': mgr, 'comments': comments, 'rating': rating
        })
    except Exception:
        pass
print("✅ Feedback loaded")

print("\n🎉 All data loaded successfully! Go to http://127.0.0.1:8000/login/")