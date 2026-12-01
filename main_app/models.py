from django.db import models

# Create your models here.


class Department(models.Model):
    name = models.CharField(max_length=100)
    class Meta:
        db_table = "Department"


class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, related_name="employees", null=True
    )

    class Meta:
        db_table = "Employee"
