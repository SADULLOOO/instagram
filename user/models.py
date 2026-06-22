from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Администратор'),
        ('moderator', 'Модератор'),
        ('user', 'Kop6ap'),
    )

    phone_number = models.CharField(max_length=15, unique=True) 
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['username'] 

    def __str__(self):
        return self.phone_number 