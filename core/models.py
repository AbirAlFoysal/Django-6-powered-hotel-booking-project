from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager
from urllib.parse import quote

from project_settings.base_model import BaseModel


class Company(BaseModel):
    name = models.CharField(max_length=128)
    base_line = models.CharField(max_length=512, blank=True, null=True)
    logo = models.URLField(max_length=200, blank=True, null=True)
    address= models.CharField(max_length=256, null=True, blank=True)



class CustomUserManager(UserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email is required.')
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """
        Create and save a superuser with the given email and password.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)


class User(AbstractUser, BaseModel):
    avatar = models.URLField(null=True, blank=True)
    company = models.OneToOneField(Company, on_delete=models.CASCADE, null=True, blank=True)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']
    
    objects = CustomUserManager()

    def __str__(self):
        return self.first_name + " " + self.last_name

    def save(self, *args, **kwargs):
        if not self.avatar:
            seed = (self.first_name + self.last_name).strip().lower()
            seed = quote(seed)
            self.avatar = f"https://api.dicebear.com/9.x/pixel-art/svg?seed={seed}"

        super().save(*args, **kwargs)
 

    

class Profile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.user.username