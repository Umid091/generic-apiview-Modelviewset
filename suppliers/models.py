from django.db import models

from django.db import models

class Supplier(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=100)
    rating = models.PositiveSmallIntegerField(default=5)
    active = models.BooleanField(default=True)


    def __str__(self):
        return self.name
