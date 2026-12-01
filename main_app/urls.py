from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("all_employees/", views.all_employees),
    path("employee_details/<int:employee_id>/", views.employee_details),
    path("create_employee/", views.create_employee),
    path("edit_employee/<int:employee_id>/", views.edit_employee),
    path("delete_employee/<int:employee_id>/", views.delete_employee),
    path("all_departments/", views.DepartmentListView.as_view()),
    path("department_detail/<int:pk>/", views.DepartmentDetailView.as_view()),
    path("create_department/", views.DepartmentCreateView.as_view()),
    path("edit_department/<int:pk>/", views.DepartmentUpdateView.as_view()),
    path("delete_department/<int:pk>/", views.DepartmentDeleteView.as_view()),
]
