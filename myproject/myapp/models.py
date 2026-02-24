from django.db import models
from django.db import models

# Create your models here.
class Property(models.Model):

    class PropertyType(models.TextChoices):
        HOME = "HOME", "Home"
        LAND = "LAND", "Land"
        APARTMENT = "APARTMENT", "Apartment"

    title = models.CharField(max_length=200)
    property_type = models.CharField(max_length=20)
    price = models.CharField(max_length=100)

    def __str__(self):
        return self.title
