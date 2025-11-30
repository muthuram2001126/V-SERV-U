import uuid
from django.db import models

# Create your models here.
from django.db import models
from users.models import CustomUser

class ServiceRequest(models.Model):
    STATUS_CHOICES = [
        ('unassigned', 'Unassigned'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=255)
    warranty_status = models.BooleanField(default=False)
    phone_number = models.CharField(max_length=15)
    alternate_phone = models.CharField(max_length=15, blank=True, null=True)
    pick_up_location = models.TextField()
    landmark = models.CharField(max_length=255, blank=True, null=True)
    pincode = models.CharField(max_length=10)
    email = models.EmailField()
    other_info = models.TextField(blank=True, null=True)
    product_submission_image = models.ImageField(upload_to='submissions/',blank=True, null=True)
    product_returned_image = models.ImageField(upload_to='returns/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    service_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unassigned')

    def __str__(self):
        return f"{self.product_name} - {self.user.username}"
