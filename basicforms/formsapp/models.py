from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    phone = models.BigIntegerField()
    address = models.CharField(max_length=100) 
    marks = models.IntegerField()

