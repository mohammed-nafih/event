from django.shortcuts import render, get_object_or_404, redirect
from .models import EventPackage, Booking
from .forms import BookingForm, ContactForm
from django.contrib import messages

# Home Page
def home(request):
    packages = EventPackage.objects.all()
    return render(request, 'home.html', {'packages': packages})
# Packages List Page
def packages_list(request):
    packages = EventPackage.objects.all()
    return render(request, 'packages_list.html', {'packages': packages})
# Package Detail Page
def package_detail(request, pk):
    package = get_object_or_404(EventPackage, id=pk)
    return render(request, 'packages_details.html', {'package': package})


def booking(request, pk):
    package = get_object_or_404(EventPackage, id=pk)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            event_date = form.cleaned_data['event_date']
            event_time = form.cleaned_data['event_time']

            is_booked = Booking.objects.filter(
                package=package,
                event_date=event_date,
                event_time=event_time,
            ).exists()

            if is_booked:
                messages.error(
                    request,
                    "Sorry, this package is already booked for that time."
                )
            else:
                booking = form.save(commit=False)
                booking.package = package
                booking.status = 'Pending'
                booking.save()
                return redirect('payment', booking.id)
    else:
        form = BookingForm()

    return render(
        request,
        'booking_form.html',
        {'form': form, 'package': package}
    )

# Contact Page
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'contact_succes.html')
    else:
        form = ContactForm()
    return render(request, 'contact_page.html', {'form': form})
def payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    if request.method == 'POST':
        booking.status = 'Confirmed'
        booking.save()
        return render(
            request,
            'payment_succes.html',
            {'booking': booking}
        )

    return render(
        request,
        'payment.html',
        {'booking': booking}
    )
