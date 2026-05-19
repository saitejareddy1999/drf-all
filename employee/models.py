from django.db import models

# Create your models here.
class employee(models.Model):
    employee_id = models.CharField(unique=True,max_length = 10)
    employee_name = models.CharField(max_length = 100)
    employee_email = models.EmailField(unique = True)
    employee_designation = models.CharField(max_length = 100)
    employee_department = models.CharField(max_length=100)
    employee_salary = models.DecimalField(max_digits=10, decimal_places=2)
    employee_date_joined = models.DateField()
    employee_is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.employee_name