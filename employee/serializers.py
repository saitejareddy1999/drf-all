from rest_framework import serializers
from .models import employee
import re
class employeeserializer(serializers.ModelSerializer):
    class Meta:
        model = employee
        fields = '__all__'
    def validate_employee_email(self,value):
        ends_With = '@gmail.com'
        if not value.endswith(ends_With):
            raise serializers.ValidationError("Email must be a company email.")
        return value
    def validate_employee_salary(self,value):
        if value < 0:
            raise serializers.ValidationError("Salary must be a positive number.")
        return value
    def validate_emp_id(self,value):
        pattern = r'EMP\d+$'
        if not re.match(pattern, value):
            raise serializers.ValidationError("Employee ID must start with 'EMP' followed by digits.")
        return value