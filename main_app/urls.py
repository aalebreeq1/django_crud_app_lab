from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('all_employees/', views.all_employees),
    path('employee_details/<int:employee_id>/', views.employee_details),
    path('create_employee/', views.create_employee),
    path('edit_employee/<int:employee_id>/', views.edit_employee),
    path('delete_employee/<int:employee_id>/', views.delete_employee)
]
