from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
    user=models.OneToOneField(User, related_name="profile", on_delete=models.CASCADE)
    address=models.CharField(max_length=500)
    mobile_no=models.CharField(max_length=10)
    image=models.ImageField(upload_to='media/')
    