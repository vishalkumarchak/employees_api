from django.db import models

class Employees(models.Model):
    name = models.CharField(max_length=50)
    dob = models.DateField()
    email = models.EmailField()  
    dept = models.CharField(max_length=100)  
    desg = models.CharField(max_length=100)  
    salary = models.IntegerField()

    def __str__(self):
        return self.name 


    