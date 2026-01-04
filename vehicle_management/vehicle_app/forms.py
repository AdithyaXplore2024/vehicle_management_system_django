from django import forms
from .models import Vehicle, Booking

class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ['registration_number', 'model', 'manufacturer', 'year', 'capacity']



# forms.py
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['vehicle_number', 'driver_name', 'date', 'pickup_location', 'drop_location']




