from django.contrib import admin
from .models import (
    Car,
    Purchase,
    Rental,
    TestDrive,
    ContactMessage,
    UserMessage,

)

# ----------------------
# CAR ADMIN
# ----------------------
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("name", "year", "price", "rental_price")
    search_fields = ("name",)
    list_filter = ("year",)


# ----------------------
# PURCHASE ADMIN
# ----------------------
@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ("user", "car", "amount", "payment_method", "created_at")
    list_filter = ("payment_method", "created_at")
    search_fields = ("car", "user__username")


# ----------------------
# RENTAL ADMIN
# ----------------------
@admin.register(Rental)
class RentalAdmin(admin.ModelAdmin):
    list_display = ("fullname", "car", "start_date", "end_date", "created_at", "total_cost")
    search_fields = ("fullname", "email", "phone")
    list_filter = ("start_date", "end_date")


# ----------------------
# TEST DRIVE ADMIN
# ----------------------
@admin.register(TestDrive)
class TestDriveAdmin(admin.ModelAdmin):
    list_display = ("fullname", "car", "date", "time", "created_at")
    search_fields = ("fullname", "email", "phone")
    list_filter = ("date", "car")


# ----------------------
# CONTACT MESSAGE ADMIN
# ----------------------
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject")
    list_filter = ("created_at",)


# ----------------------
# USER MESSAGE ADMIN
# ----------------------
@admin.register(UserMessage)
class UserMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "sender", "recipient", "created_at", "is_read")
    search_fields = ("subject", "body", "recipient__username")
    list_filter = ("created_at", "is_read")

    # Auto-assign sender if admin is creating the message
    def save_model(self, request, obj, form, change):
        if not obj.sender_id:
            obj.sender = request.user
        super().save_model(request, obj, form, change)



