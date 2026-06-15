from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class profile(models.Model):   
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fathers_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=13)
    national_code = models.CharField(max_length=10)
    image = models.ImageField(upload_to="account/profile")
 

    def __str__(self):
        return self.user.username
    
class user(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=255)