from django.db import models

# Create your models here.
class Course_Details(models.Model):
    name = models.CharField(max_length=20)
    price = models.IntegerField()
    desc = models.CharField(max_length=255)
    offer = models.BooleanField(default=False)
    image = models.ImageField(upload_to='pics/')