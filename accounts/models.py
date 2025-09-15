from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin
from django.utils import timezone

class UserManager(BaseUserManager):
    def create_user(self, email, full_name=None, password=None, role='employee', **extra_fields):
        if not email:
            raise ValueError("User Must Have An Email Address ")
        
        email = self.normalize_email(email)
        user = self.model(email = email, full_name=full_name, password=password, role=role, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    

    def create_superuser(self, email, full_name = None, password = None, **extra_fields):
        user = self.create_user(email = email, full_name=full_name, password=password, **extra_fields)
        user.is_staff = True
        user.is_superuser = True
        user.save(using = self._db)
        return user
    


ROLE_CHOICES = (
    ('employee', 'Employee'),
    ('manager', 'Manager'),
    ('admin', 'Administrator'),
)

class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True, max_length=255)
    full_name = models.CharField(max_length=255, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='employee')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)  # for admin site
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name"]

    def __str__(self):
        return f"{self.email} ({self.role})"

    @property
    def is_manager(self):
        return self.role == 'manager' or self.role == 'admin'