from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.regist, name='employees-create'),  # POST - Create employee
    path('employees/', views.show, name='employees-list'),  # GET - List employees
    path('employees/<int:pk>/', views.individual, name='employee-detail'),  # GET - Retrieve an employee
    path('employees/<int:pk>/modify/', views.modify, name='modify-employee'), # PUT/PATCH - full/partial update 
    path('employees/<int:pk>/delete/', views.delete_employee, name='delete-employee'),  # DELETE - Remove an employee
]