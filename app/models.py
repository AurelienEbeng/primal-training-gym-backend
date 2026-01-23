from django.db import models

# Create your models here.
class Reservations(models.Model):
    classType = models.CharField(max_length=100)
    time = models.TimeField()
    date = models.DateField()
