from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Employees  
from .serializers import * 
from rest_framework import status 



# POST Request - Register a new Employee
@api_view(['POST'])
def regist(request):
    serializer = EmployeesSerializer(data=request.data)
    
    if serializer.is_valid():  
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)  

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 



# GET Request - Show all Employees
@api_view(['GET'])
def show(request):
    employees = Employees.objects.all()  
    serializer = EmployeesSerializer(employees, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK) 

# GET Request - Show Individual Employee
@api_view(['GET'])
def individual(request, pk):
    try:
        employee = Employees.objects.get(pk=pk)  
    except Employees.DoesNotExist:
        return Response({"error": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = EmployeesSerializer(employee)  
    return Response(serializer.data, status=status.HTTP_200_OK) 




# Full update requires all fields
# Partial update requires one fields
@api_view(['PUT', 'PATCH'])
def modify(request, pk):
    try:
        employee = Employees.objects.get(pk=pk)
    except Employees.DoesNotExist:
        return Response({"error": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = EmployeesSerializer(instance=employee, data=request.data, partial=True)  # partial=True allows partial updates
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,  status=status.HTTP_200_OK)
    
    return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)



@api_view(['DELETE'])
def delete_employee(request, pk):
    try:
        employee = Employees.objects.get(id=pk)
    except Employees.DoesNotExist:
        return Response({"error": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)
    
    employee.delete() 
    return Response({"message": "Employee deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
