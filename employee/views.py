from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Employee
from .serializer import EmployeeSerializer

# Create your views here.
class EmployeeViewSet(ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    