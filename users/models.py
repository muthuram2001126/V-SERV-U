import uuid
from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    phone_number = models.CharField(max_length=15, unique=True)
    alternate_phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField()
    role = models.CharField(max_length=10, choices=[('user', 'User'), ('admin', 'Admin')], default='user')
    is_active = models.BooleanField(default=True)
    groups = models.ManyToManyField( 'auth.Group', related_name='customuser_set', blank=True )
    user_permissions = models.ManyToManyField( 'auth.Permission', related_name='customuser_set', blank=True )
                                    
    def __str__(self):
        return self.username

# import uuid
# from django.contrib.auth.models import AbstractUser
# from django.db import models

# class CustomUser(AbstractUser):
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     groups = models.ManyToManyField( 'auth.Group', related_name='customuser_set', blank=True )
#     user_permissions = models.ManyToManyField( 'auth.Permission', related_name='customuser_set', blank=True )
             
#     def __str__(self):
#         return self.username
