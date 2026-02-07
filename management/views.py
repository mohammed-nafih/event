from django.shortcuts import render, get_object_or_404, redirect
from .models import EventPackage
from .forms import BookingForm, ContactForm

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

# Booking Form
def booking(request, pk):
    package = get_object_or_404(EventPackage, id=pk)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.package = package
            booking.save()
            return render(request, 'booking_success.html', {'package': package})
    else:
        form = BookingForm()
    return render(request, 'booking_form.html', {'form': form, 'package': package})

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
