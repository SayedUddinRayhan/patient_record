from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Patient(models.Model):
    name = models.CharField(max_length=255)
    referred_by = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True)
    date_referred = models.DateField()

    def __str__(self):
        return self.name
