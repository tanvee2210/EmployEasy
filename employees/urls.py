from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.landing_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
   path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_add, name='employee_add'),
    path('employees/<int:pk>/', views.employee_detail, name='employee_detail'),
    path('employees/<int:pk>/edit/', views.employee_edit, name='employee_edit'),
    path('employees/<int:pk>/delete/', views.employee_delete, name='employee_delete'),

    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.department_add, name='department_add'),

    path('projects/', views.project_list, name='project_list'),
    path('projects/add/', views.project_add, name='project_add'),

    path('employee-projects/', views.employee_project_list, name='employee_project_list'),
    path('employee-projects/add/', views.employee_project_add, name='employee_project_add'),

    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.attendance_add, name='attendance_add'),

    path('salary/', views.salary_list, name='salary_list'),
    path('salary/add/', views.salary_add, name='salary_add'),

    path('leave/', views.leave_list, name='leave_list'),
    path('leave/add/', views.leave_add, name='leave_add'),
    path('leave/<int:pk>/update-status/', views.leave_update_status, name='leave_update_status'),

    path('feedback/', views.feedback_list, name='feedback_list'),
    path('feedback/add/', views.feedback_add, name='feedback_add'),

    path('my/profile/', views.my_profile, name='my_profile'),
    path('my/attendance/', views.my_attendance, name='my_attendance'),
    path('my/salary/', views.my_salary, name='my_salary'),
    path('my/leave/', views.my_leave, name='my_leave'),
    path('my/feedback/', views.my_feedback, name='my_feedback'),
]