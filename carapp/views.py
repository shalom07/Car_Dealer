from django.shortcuts import render
from django.contrib.auth.decorators import login_required
#Create your views here
def index(request):
    return render(request,'index.html')

def portfolio(request):
    return render(request,'portfolio-details.html')

def portfoliodetails(request):
    return render(request,'portfolio-details.html')

def login(request):
    return render(request,'login.html')

def dashboard(request):
    return render(request,'dashboard.html')

def register(request):
    return render(request,'register.html')

def privacy(request):
    return render(request,'privacy.html')

def service(request):
    return render(request,'service-details.html')

def terms(request):
    return render(request,'terms.html')

def explore(request):
    return render(request,'explore.html')

def purchase(request):
    return render(request,'purchase.html')

def checkout(request):
    return render(request,'checkout.html')

def confirm_purchase(request):
    return render(request,'confirm_purchase.html')

def service_view(request):
    return render(request,'service.html')


@login_required
def dashboard_view(request):
    return render(request, 'dashboard.html')


# views.py
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib import messages

def register_view(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirmPassword")

        # Validation checks
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered")
            return redirect("register")

        # Create user (using email as username)
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=fullname
        )

        # Log them in immediately
        login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect("dashboard")

    return render(request, "register.html")

#Purchase car
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

# Import your models
from .models import Car, Purchase

def purchase_view(request):
    cars = Car.objects.all()
    return render(request, "purchase.html", {"cars": cars})


def checkout_view(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, "checkout.html", {"car": car})


def confirm_purchase_view(request, car_id):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        payment_method = request.POST.get("payment_method")

        Purchase.objects.create(
            car_id=car_id,
            fullname=fullname,
            email=email,
            phone=phone,
            payment_method=payment_method
        )

        messages.success(request, "Purchase confirmed successfully!")
        return redirect("dashboard")

    # If GET request, redirect back to checkout
    return redirect("checkout", car_id=car_id)

#Confirm_purchase
from django.shortcuts import render, get_object_or_404
from .models import Car, Purchase

from django.shortcuts import render, redirect, get_object_or_404
from .models import Car, Purchase
from django.contrib import messages


def purchase_view(request):
    cars = Car.objects.all()
    return render(request, "purchase.html", {"cars": cars})


def confirm_purchase_view(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    if request.method == "POST":
        purchase = Purchase.objects.create(
            car=car,
            fullname=request.POST.get("fullname"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            payment_method=request.POST.get("payment_method")
        )

        messages.success(request, "Purchase completed successfully!")
        return render(request, "confirm_purchase.html", {
            "purchase": purchase,
            "car": car
        })

    # If someone loads this URL without posting the form:
    return redirect("checkout", car_id=car_id)

#Test drive booking
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Car, TestDrive

def book_test_drive_view(request):
    if request.method == "POST":
        car_id = request.POST.get("car_id")
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        date = request.POST.get("date")
        time = request.POST.get("time")

        TestDrive.objects.create(
            car_id=car_id,
            fullname=fullname,
            email=email,
            phone=phone,
            date=date,
            time=time
        )
        messages.success(request, "Test drive booked successfully!")
        return redirect("dashboard")

    cars = Car.objects.all()
    return render(request, "book_test_drive.html", {"cars": cars})


#booking details
from django.shortcuts import render
from django.utils.timezone import now
from .models import TestDrive

def test_drive_history_view(request):
    bookings = TestDrive.objects.filter(email=request.user.email)  # filter by logged-in user
    return render(request, "test_drive_history.html", {
        "bookings": bookings,
        "today": now().date()
    })

#Rentals
from django.shortcuts import render, get_object_or_404
from .models import Car

def rentals_view(request):
    rental_cars = Car.objects.exclude(rental_price__isnull=True)
    return render(request, "rentals.html", {"rental_cars": rental_cars})


from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Car, Rental

def rent_checkout_view(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, "rent_checkout.html", {"car": car})

def confirm_rent_view(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    if request.method == "POST":
        # Convert string dates -> Python date objects
        start_date = datetime.strptime(request.POST.get("start_date"), "%Y-%m-%d").date()
        end_date = datetime.strptime(request.POST.get("end_date"), "%Y-%m-%d").date()

        rental = Rental.objects.create(
            car=car,
            fullname=request.POST.get("fullname"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            start_date=start_date,
            end_date=end_date
        )

        messages.success(request, f"Rental confirmed! Total cost: ${rental.total_cost()}")
        return redirect("dashboard")

#My rentals
from django.shortcuts import render
from .models import Rental

def my_rentals_view(request):
    rentals = Rental.objects.filter(email=request.user.email)  # or link rentals to user FK
    return render(request, "my_rentals.html", {"rentals": rentals})


#Message
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage

def index_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message_text = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message_text
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect("index")  # reload index page

    return render(request, "index.html")

#My messages_view
from .models import UserMessage

@login_required
def my_messages_view(request):
    messages = UserMessage.objects.filter(recipient=request.user).order_by("-created_at")
    # Mark all as read once user visits
    messages.update(is_read=True)
    return render(request, "my_messages.html", {"messages": messages})


#Reply Section
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserMessage
from django.contrib.auth.models import User

@login_required
def reply_message_view(request, message_id):
    original = get_object_or_404(UserMessage, id=message_id, recipient=request.user)

    if request.method == "POST":
        body = request.POST.get("body")
        admin_user = User.objects.filter(is_superuser=True).first()  # send reply to first admin

        UserMessage.objects.create(
            sender=request.user,
            recipient=admin_user,
            subject=f"Re: {original.subject}",
            body=body
        )
        messages.success(request, "Your reply has been sent to the admin.")
        return redirect("my_messages")

    return render(request, "reply_message.html", {"original": original})

@login_required
def my_messages_view(request):
    user_messages = UserMessage.objects.filter(recipient=request.user).order_by("-created_at")
    user_messages.update(is_read=True)
    return render(request, "my_messages.html", {"user_messages": user_messages})


from django.db import models
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import UserMessage

@login_required
def chat_history_view(request):
    chat_messages = UserMessage.objects.filter(
        models.Q(sender=request.user) | models.Q(recipient=request.user)
    ).order_by("created_at")
    return render(request, "chat_history.html", {"chat_messages": chat_messages})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import PurchaseForm

@login_required
def purchase_view(request):
    if request.method == "POST":
        form = PurchaseForm(request.POST)
        if form.is_valid():
            purchase = form.save(commit=False)
            purchase.user = request.user   # tie purchase to logged-in user
            purchase.save()
            return redirect("purchase_success")
    else:
        form = PurchaseForm()
    return render(request, "purchase.html", {"form": form})


#Video showroom


@login_required
def video_showroom_view(request):
    return render(request, "video_showroom.html")

#Contact
from django.shortcuts import render, redirect
from .models import ContactMessage

def contact_view(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message"),
        )
        return redirect("contact")  # or back to index with a success message
    return render(request, "index.html")
