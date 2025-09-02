from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=50) 
    dob = models.DateField()
    programming = models.CharField(max_length=50)
    dept = models.CharField(max_length=40)
    email = models.CharField(max_length=100)  
    phone = models.CharField(max_length=15) 
    address = models.TextField() 

    def __str__(self):
        return self.name
