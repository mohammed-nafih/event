from django.db import models

# Create your models here.
# Event Package
class EventPackage(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=50, blank=True)  # e.g., "4 hours"
    image = models.ImageField(upload_to='packages/', blank=True, null=True)

    def __str__(self):
        return self.name

# Booking
class Booking(models.Model):
    package = models.ForeignKey(EventPackage, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    event_date = models.DateField()
    event_time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')  # Pending / Confirmed

    def __str__(self):
        return f"{self.full_name} - {self.package.name}"

# Contact Message
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"
