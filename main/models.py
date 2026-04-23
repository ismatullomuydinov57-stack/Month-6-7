from tkinter.constants import CASCADE

from django.db import models

# Create your models here.

class Brand(models.Model):
    name=models.CharField(max_length=150)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Name: {self.name} Pk: {self.pk}"


class Car(models.Model):
    name = models.CharField(max_length=150)
    color = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    image=models.ImageField(upload_to='images/', blank=True, null=True, default='images/default.png')

    brand=models.ForeignKey(Brand, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Name: {self.name} Pk: {self.pk}"

