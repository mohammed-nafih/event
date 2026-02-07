
# Register your models here.
from django.contrib import admin
from .models import EventPackage, Booking, ContactMessage

admin.site.register(EventPackage)
admin.site.register(Booking)
admin.site.register(ContactMessage)
