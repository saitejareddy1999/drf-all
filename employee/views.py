from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from .serializers import employeeserializer
from .models import employee
from rest_framework.response import Response

# Create your views here.
# api view
# class EmployeeView(APIView):
#     def get(self,request):
#         employees = employee.objects.all()
#         serializer = employeeserializer(employees,many=True)
#         return Response(serializer.data)
#     def post(self,request):
#         serializer = employeeserializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=201)
#         return Response(serializer.errors,status=400)
# class EmployeeDetailView(APIView):
#     def get(self,request,pk):
#         emp = get_object_or_404(employee,pk=pk)
#         serializer = employeeserializer(emp)
#         return Response(serializer.data)
#     def put(self,request,pk):
#         emp = get_object_or_404(employee,pk=pk)
#         serializer = employeeserializer(emp,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors,status=400)
#     def delete(self,request,pk):
#         emp = get_object_or_404(employee,pk=pk)
#         emp.delete()
#         return Response(status=204)
# mixins
# from rest_framework import mixins,generics
# class EmployeeView(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset = employee.objects.all()
#     serializer_class = employeeserializer
#     def get(self,request):
#         return self.list(request)
#     def post(self,request):
#         return self.create(request) 
# class EmployeeDetailView(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset = employee.objects.all()
#     serializer_class = employeeserializer
#     def get(self,request,pk):
#         return self.retrieve(request,pk)
#     def put(self,request,pk):
#         return self.update(request,pk)
#     def delete(self,request,pk):
#         return self.destroy(request,pk)
# generic views
# from rest_framework import generics
# class EmployeeView(generics.ListCreateAPIView):
#     queryset = employee.objects.all()
#     serializer_class = employeeserializer
# class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = employee.objects.all()
#     serializer_class = employeeserializer
# viewsets
from rest_framework import viewsets
from .paginator import EmployeePageNumberPagination,EmployeeLimitOffsetPagination
class EmployeeView(viewsets.ModelViewSet):
    queryset = employee.objects.all()
    serializer_class = employeeserializer
    # pagination_class=EmployeePageNumberPagination
    pagination_class = EmployeeLimitOffsetPagination
    def get_queryset(self):
        queryset = employee.objects.all()
        # by employee name
        name = self.request.query_params.get('employee_name')
        if name:
            queryset = queryset.filter(employee_name__icontains=name)
        return queryset
        #filter by designation
        designation = self.request.query_params.get('employee_designation')
        if designation:
            queryset = queryset.filter(employee_designation__icontains=designation)
        return queryset
        # filter by department_id range
        department_id_min = self.request.query_params.get('employee_id_min')
        department_id_max = self.request.query_params.get('employee_id_max')
        if department_id_min and department_id_max:
            queryset = queryset.filter(employee_id__range=(department_id_min, department_id_max))
        return queryset 
        # filter by salary range
        salary_min = self.request.query_params.get('employee_salary_min')   
        salary_max = self.request.query_params.get('employee_salary_max')   
        if salary_min and salary_max:
            queryset = queryset.filter(employee_salary__range=(salary_min, salary_max))
        return queryset