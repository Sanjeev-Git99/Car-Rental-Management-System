from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login', views.login_view, name='login'),
    path('logout', views.logout_view, name='logout'),
    path('Admin', views.admin_login_view, name='Admin'),
    path('register', views.Register_view, name='register'),
    path('dashboard', views.user_dash, name='userdashboard'),
    path('add-car', views.add_cars, name='addcars'),
    path('remove-car', views.remove_cars, name='removecars'),
    path('remove-car/<int:pk>/', views.remove_car, name='removecar'),
    path('analys-car', views.analys_cars, name='analyscars'),
    path('book-car', views.Book_car, name='bookcar'),
    path('book-history', views.Book_History, name='bookhistory'),
    path('car-search', views.cars_check, name='cars_search'),
    path('profile', views.create_profile, name='profile'),
    path('approve-booking/<int:pk>/', views.approve_booking, name='approve_booking')
]
