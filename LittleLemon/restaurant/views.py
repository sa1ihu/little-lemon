from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import Booking
from .forms import BookingForm
import json


def book(request):
    """Booking form page"""
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect('book')
            except:
                # Handle duplicate booking error
                form.add_error(None, 'This time slot is already booked for the selected date.')
    else:
        form = BookingForm()

    # Get today's date for default selection
    today = timezone.now().date()

    return render(request, 'book.html', {
        'form': form,
        'today': today
    })


def reservations(request):
    """Display all reservations as JSON"""
    bookings = Booking.objects.all().order_by('reservation_date', 'reservation_time')
    return render(request, 'reservations.html', {'bookings': bookings})


def bookings_api(request):
    """API endpoint for bookings - can filter by date"""
    date = request.GET.get('date')

    if date:
        bookings = Booking.objects.filter(reservation_date=date).order_by('reservation_time')
    else:
        bookings = Booking.objects.all().order_by('reservation_date', 'reservation_time')

    bookings_list = []
    for booking in bookings:
        bookings_list.append({
            'model': 'restaurant.booking',
            'pk': booking.pk,
            'fields': {
                'first_name': booking.first_name,
                'reservation_date': booking.reservation_date.strftime('%Y-%m-%d'),
                'reservation_time': booking.reservation_time.strftime('%H:%M'),  # Add this back
                'reservation_slot': booking.reservation_slot,  # Keep this for JSON
            }
        })

    return JsonResponse(bookings_list, safe=False)