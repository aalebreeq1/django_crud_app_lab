from django.shortcuts import render
from django.shortcuts import redirect
from .models import Employee
from .forms import EmployeeForm

# Create your views here.


def home(request):
    return render(request, "home.html")


def all_employees(request):
    employees = Employee.objects.all()
    return render(request, "all_employees.html", {"employees": employees})


def employee_details(request, employee_id):
    employee = Employee.objects.get(id=employee_id)
    return render(request, "employee_details.html", {"employee": employee})


def create_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("all_employees")
    return render(request, "employee_form.html", {"form": EmployeeForm()})


def edit_employee(request, employee_id):
    employee = Employee.objects.get(id=employee_id)
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect("all_employees/")
    return render(
        request, "employee_form.html", {"form": EmployeeForm(instance=employee)}
    )


def delete_employee(request, employee_id):
    employee = Employee.objects.get(id=employee_id)  # gets the employee from db based on id
    employee.delete()  # deletes the employee with the given id
    return redirect("/all_employees/")  # redirects the user to /all_employees
