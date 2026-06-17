from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class User(AbstractUser):
    is_customer= models.BooleanField(default=False)
    is_vendor= models.BooleanField(default=False)
     
    def profile_data(self):
        if self.is_customer:
            return self.is_customer
        if self.is_vendor:
            return self.is_vendor
        return None



class Vendor(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,help_text='Vendor User',related_name='vendor_profile')
    team_size=models.IntegerField(default=1)
    working_time=models.CharField(max_length=100,default='9-5')
    working_days=models.CharField(max_length=100,default='Mn-Fri')
    class Status(models.TextChoices):
        PLUMBER='Plumber','Plumber'
        ELECTRICIAN='Electrician','Electrician'
        
    status=models.CharField(max_length=15,choices=Status.choices,default=Status.PLUMBER)


class Customer(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,help_text='Customer_profile',related_name='customer_profile')
    address=models.CharField(max_length=225)
    
    

    
    
    
    
    
    
    
    
    
    
    
    
    
    
     
#     def __str__(self):
#         return self.user.username
# class Customer(models.Model):
#     user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,help_text='Customer User',related_name='customer_profile')
#     address=models.CharField(max_length=225)
    
#     def __str__(self):
#         return self.user.username
    
# Create your models here.
