from django.db import models
from django.contrib.auth.models import User

# Car model
class Car(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)  # purchase price
    rental_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  # daily rental rate
    image = models.ImageField(upload_to='cars/')

    def __str__(self):
        return f"{self.name} ({self.year})"


# Purchase model


class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.CharField(max_length=200)  # or ForeignKey to Car model if you have one
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0  # ✅ prevents migration errors
    )
    payment_method = models.CharField(
        max_length=50,
        choices=[
            ("cash", "Cash"),
            ("card", "Card"),
            ("bank_transfer", "Bank Transfer"),
            ("mobile_money", "Mobile Money"),
        ],
        default="cash"  # ✅ ensures existing rows get a value
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.car} (${self.amount})"


# Rental booking model
class Rental(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def total_days(self):
        days = (self.end_date - self.start_date).days
        return days if days > 0 else 1

    def total_cost(self):
        if not self.car.rental_price:
            return 0
        return self.total_days() * self.car.rental_price

    def __str__(self):
        return f"{self.fullname} - {self.car.name} ({self.start_date} to {self.end_date})"


# Test drive booking model
class TestDrive(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.fullname} - {self.car.name} on {self.date} at {self.time}"

#Message
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"

#Messages
 # ✅ import User

class UserMessage(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sent_messages")
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="received_messages")
    subject = models.CharField(max_length=200)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Message to {self.recipient.username}: {self.subject}"



