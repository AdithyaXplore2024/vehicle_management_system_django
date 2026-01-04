from django.db import models




class Vehicle(models.Model):
    registration_number = models.CharField(max_length=20, unique=True)
    model = models.CharField(max_length=50)
    manufacturer = models.CharField(max_length=50)
    year = models.CharField(max_length=50)
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return self.registration_number
    


class Booking(models.Model):
    vehicle_number = models.CharField(max_length=50)
    driver_name = models.CharField(max_length=50)
    date = models.CharField(max_length=50)
    pickup_location = models.CharField(max_length=50)
    drop_location = models.CharField(max_length=50)

    def __str__(self):
        return self.vehicle_number
    
