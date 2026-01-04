from django.contrib import admin
from .models import Vehicle, Booking


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('registration_number', 'model', 'manufacturer', 'year', 'capacity')
    search_fields = ('registration_number', 'model', 'manufacturer')
    list_filter = ('manufacturer', 'year')



@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('vehicle_number', 'driver_name', 'date', 'pickup_location', 'drop_location')
    list_filter = ('date', 'vehicle_number', 'driver_name')
    search_fields = ('vehicle_number', 'driver_name')
    

