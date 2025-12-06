
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from carapp import views

urlpatterns = [
    # URL mapping
path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

# Login / Logout
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # Password reset
    path('password_reset/',
         auth_views.PasswordResetView.as_view(template_name='password_reset.html'),
         name='password_reset'),
    path('password_reset/done/',
         auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'),
         name='password_reset_done'),
    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'),
         name='password_reset_confirm'),
    path('reset/done/',
         auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'),
         name='password_reset_complete'),

    #Register
    path("register/", views.register_view, name="register"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
        # your login view
    path("dashboard/", views.dashboard_view, name="dashboard"),

     #Purchase
path("purchase/", views.purchase_view, name="purchase"),
path("checkout/<int:car_id>/", views.checkout_view, name="checkout"),

path("checkout/<int:car_id>/", views.checkout_view, name="checkout"),
path("confirm_purchase/<int:car_id>/", views.confirm_purchase_view, name="confirm_purchase"),



path('', views.index),

    path('portfolio/',views.portfolio,name='portfolio'),

    path('login/',views.login,name='login'),

    path('privacy/',views.privacy,name='privacy'),

    path('service-details/',views.service,name='service-details'),

    path(' terms/',views.terms,name='terms'),

    path('register/',views.register,name='register'),

    path('dashboard/',views.dashboard,name='dashboard'),

    path('portfoliodetails/',views.portfoliodetails,name='portfoliodetails'),

    path('explore/',views.explore,name='explore'),

    path('purchase/',views.purchase,name='purchase'),

    path('checkout/',views.checkout,name='checkout'),

    path('confirm_purchase/',views.confirm_purchase,name='confirm_purchase'),

    path("test-drive/", views.book_test_drive_view, name="book_test_drive"),

    path("test-drive/history/", views.test_drive_history_view, name="test_drive_history"),

    path('service_view/',views.service_view,name="service"),

    path("rentals/", views.rentals_view, name="rentals"),

    path("rent-checkout/<int:car_id>/", views.rent_checkout_view, name="rent_checkout"),

    path("rent-checkout/<int:car_id>/", views.rent_checkout_view, name="rent_checkout"),
    path("confirm-rent/<int:car_id>/", views.confirm_rent_view, name="confirm_rent"),

    path("my-rentals/", views.my_rentals_view, name="my_rentals"),


    path("", views.index_view, name="index"),  # index page with form

    path("my-messages/", views.my_messages_view, name="my_messages"),

    path("reply/<int:message_id>/", views.reply_message_view, name="reply_message"),


    path("my-messages/", views.my_messages_view, name="my_messages"),
    path("chat-history/", views.chat_history_view, name="chat_history"),


    path("dashboard/video-showroom/", views.video_showroom_view, name="video_showroom"),


    path("contact/",views.contact_view,name="contact"),



]
