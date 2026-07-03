from django.db import models

# Create your models here.
class Account(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=12, unique= True)
    year = models.IntegerField(max_length=15)
    
    def __str__(self):
        return self.last_name