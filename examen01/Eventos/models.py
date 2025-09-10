from django.db import models

# Create your models here.

class Item(models.Model):
    nombre = models.CharField(max_length=100)
    lugar = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre
