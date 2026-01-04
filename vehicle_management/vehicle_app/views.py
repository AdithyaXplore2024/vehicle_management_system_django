from django.shortcuts import render, get_object_or_404, redirect, HttpResponse
from .models import Vehicle, Booking
from .forms import VehicleForm, BookingForm
from django.contrib import messages




def dashboard(request):
    return render(request, 'vehicle_app/dashboard.html')

def about(request):
    return render(request, 'vehicle_app/about.html')

def vehicle_list(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'vehicle_app/vehicle_list.html', {'vehicles': vehicles})


def vehicle_detail(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    return render(request, 'vehicle_app/vehicle_detail.html', {'vehicle': vehicle})


def vehicle_add(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('vehicle_list')
    else:
        form = VehicleForm()
    return render(request, 'vehicle_app/vehicle_add.html', {'form': form})


def vehicle_update(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            return redirect('vehicle_list')
    else:
        form = VehicleForm(instance=vehicle)
    return render(request, 'vehicle_app/vehicle_update.html', {'form': form})


def vehicle_delete(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        vehicle.delete()
        return redirect('vehicle_list')
    return render(request, 'vehicle_app/vehicle_delete.html', {'vehicle': vehicle})




def booking_history(request):
    bookings = Booking.objects.all()
    return render(request, 'vehicle_app/booking_history.html', {'bookings': bookings})

def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'vehicle_app/booking_detail.html', {'booking': booking})  # fixed key

def booking_add(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booking_history')
    else:
        form = BookingForm()
    return render(request, 'vehicle_app/booking_add.html', {'form': form})

def booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            return redirect('booking_history')
    else:
        form = BookingForm(instance=booking)
    return render(request, 'vehicle_app/booking_update.html', {'form': form, 'booking': booking})  # fixed key

def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.delete()
        return redirect('booking_history')
    return render(request, 'vehicle_app/booking_delete.html', {'booking': booking})  # fixed key






def search_vehicle(request):
    vehicles = None
    if request.method == 'POST':
        reg_no = request.POST.get('registration_number', '').strip()
        model = request.POST.get('model', '').strip()

        # Filter based on input, ignore empty fields
        filters = {}
        if reg_no:
            filters['registration_number__icontains'] = reg_no
        if model:
            filters['model__icontains'] = model

        vehicles = Vehicle.objects.filter(**filters)

    return render(request, 'vehicle_app/search_vehicle.html', {'vehicles': vehicles})


def search_booking(request):
    bookings = None
    if request.method == 'POST':
        vehicle_number = request.POST.get('vehicle_number', '').strip()
        driver_name = request.POST.get('driver_name', '').strip()

        filters = {}
        if vehicle_number:
            filters['vehicle_number__icontains'] = vehicle_number
        if driver_name:
            filters['driver_name__icontains'] = driver_name

        bookings = Booking.objects.filter(**filters)

    return render(request, 'vehicle_app/search_booking.html', {'bookings': bookings})

def contact(request):
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # You can process/store the message here...

        # Set success notification
        messages.success(request, "Message sent successfully!")

        # Redirect to avoid form resubmission on refresh
        return redirect('contact')

    return render(request, 'vehicle_app/contact.html')






