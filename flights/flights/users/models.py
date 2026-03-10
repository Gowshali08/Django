from django.db import models

# Create your models here.
class userdetails(models.model):
    name = models.CharField(max_length=100)
    age = models.BigIntegerField()
    address = models.CharField(max_length=100)

class status(models.model):
    title = models.CharField(max_length =100)
    sub_title = models.CharField(max_length=100) 
    upload_time = models.DateTimeField(auto_now_add=True)
    description = models.TextField()
    status_pic = models.ImageField(upload_to='status/', blank=True,null=True) 
    user = models.ForeignKey(userdetails,on_delete=models.CASCADE)  
    