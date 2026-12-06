
from django.db import models

class LibraryResource(models.Model):
    resource_id = models.AutoField(primary_key=True)
    resource_name = models.CharField(max_length=150)
    author_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    rental_fee = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.resource_name
