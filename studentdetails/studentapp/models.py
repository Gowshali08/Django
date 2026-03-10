from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    USN = models.CharField(max_length=100)
    address= models.CharField(max_length=100)
    marks = models.IntegerField()

    def __str__(self):
        return self.name + "  "+ str(self.marks)
