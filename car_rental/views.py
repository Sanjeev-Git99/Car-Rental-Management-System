from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import car, Bookcar, allotcar, profile

def home(request):
    return render(request, 'home.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'login successfull')
            return redirect('home')
        else:
            messages.error(request, 'please check the details properly')
            return redirect('login')
    return render(request, 'user.html')

def admin_login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            if user.is_staff:
                login(request, user)
                messages.success(request, 'admin login successfull')
                return redirect('home')
            else:
                messages.error(request, "sorry you'r not admin/staff")
                return redirect('login')
        else:
            messages.error(request, 'please check password | username')
            return redirect('Admin')
    return render(request, 'admin.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def Register_view(request):
    if request.method == 'POST':
        First_Name = request.POST.get('name')
        Email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirmation_password = request.POST.get('confirm_password')
        select_user = request.POST.get('select_user')
        
        if select_user == 'admin':
            is_staff_user = True
        else:
            is_staff_user = False
            
        if password == confirmation_password:
            user_exists = User.objects.filter(username=username).exists()
            if user_exists:
                messages.error(request, 'username already exist use different')
                return redirect('register')
            else:
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    email=Email,
                    first_name=First_Name,
                    is_staff=is_staff_user
                )
                user.save()
                messages.success(request, 'created account successfully')
                return redirect('login')
        else:
            messages.error(request, 'password should same password twice')
            return redirect('register')
    return render(request, 'register.html')

@login_required
def user_dash(request):
    # Retrieve some basic summary context for dashboard cards
    context = {}
    if not request.user.is_staff:
        context['has_profile'] = hasattr(request.user, 'profile')
        context['booking_count'] = Bookcar.objects.filter(user=request.user).count()
        context['pending_booking_count'] = Bookcar.objects.filter(user=request.user, status='pending').count()
    return render(request, 'rental.html', context)

@login_required
def add_cars(request):
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Staff only.')
        return redirect('home')
        
    Addcar = True
    if request.method == "POST":
        Car = request.POST.get('car_name')
        car_model = request.POST.get('car_model')
        year = request.POST.get('car_year')
        seater = request.POST.get('seater')
        price = request.POST.get('car_price')
        car_No = request.POST.get('car_number')
        
        data = car.objects.create(
            car=Car,
            car_No=car_No,
            car_model=car_model,
            year=year,
            seater=seater,
            price=price
        )
        data.save()
        messages.success(request, 'Car added successfully')
        return redirect('userdashboard')
    return render(request, 'adminactions.html', {'Addcar': Addcar})

@login_required
def remove_cars(request):
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Staff only.')
        return redirect('home')
        
    Remove = car.objects.all()
    return render(request, 'adminactions.html', {'Remove': Remove})

@login_required
def remove_car(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Staff only.')
        return redirect('home')
        
    try:
        car_to_remove = car.objects.get(id=pk)
        car_to_remove.delete()
        messages.success(request, 'Car removed successfully')
    except car.DoesNotExist:
        messages.error(request, 'Car not found')
    return redirect('removecars')

@login_required
def analys_cars(request):
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Staff only.')
        return redirect('home')
        
    # Render all user bookings for analysis/reporting
    analys = Bookcar.objects.all().order_by('-id')
    return render(request, 'history.html', {'History': analys, 'is_analysis': True})

@login_required
def Book_car(request):
    if request.method == "POST":
        user = request.user
        Start_date = request.POST.get('period_start')
        end_date = request.POST.get('period_end')
        pickup_location = request.POST.get('pickup_location')
        drop_location = request.POST.get('location')
        seater = request.POST.get('seater')
        car_info = request.POST.get('car_info')
        pay_info = request.POST.get('payment_info')
        
        data = Bookcar.objects.create(
            user=user,
            Start_date=Start_date,
            end_date=end_date,
            pickup_location=pickup_location,
            drop_location=drop_location,
            seater=seater,
            car_info=car_info,
            pay_info=pay_info
        )
        data.save()
        
        # Link to actual car if a matching one is found to complete allotcar link
        try:
            matched_car = car.objects.filter(car_model__icontains=car_info.split(' - ')[-1] if ' - ' in car_info else car_info).first()
            if matched_car:
                allotcar.objects.create(Book=data, car=matched_car)
        except Exception:
            pass
            
        messages.success(request, 'Booking request submitted successfully')
        return redirect('userdashboard')
        
    # GET request: check if a specific car was requested via query parameter
    preselected_car = None
    car_id = request.GET.get('car_id')
    if car_id:
        try:
            preselected_car = car.objects.get(id=car_id)
        except car.DoesNotExist:
            pass
            
    cars = car.objects.all()
    return render(request, 'book.html', {'cars': cars, 'preselected_car': preselected_car})

@login_required
def Book_History(request):
    data = Bookcar.objects.filter(user=request.user).order_by('-id')
    return render(request, 'history.html', {'History': data})

@login_required
def cars_check(request):
    data = car.objects.all()
    return render(request, 'browse.html', {'Available': data})

@login_required
def create_profile(request):
    has_prof = hasattr(request.user, 'profile')
    if has_prof:
        Profile = request.user.profile
        if request.method == "POST":
            # Allow updating profile
            Profile.Full_Name = request.POST.get('fullname')
            Profile.Address = request.POST.get('address')
            Profile.Number = request.POST.get('contact')
            Profile.driving_L_No = request.POST.get('license')
            Profile.save()
            messages.success(request, 'Profile updated successfully')
            return redirect('profile')
        return render(request, 'create.html', {'profile': Profile})
    else:
        Profile = None
        if request.method == "POST":
            Full_Name = request.POST.get('fullname')
            Address = request.POST.get('address')
            Number = request.POST.get('contact')
            driving_L_No = request.POST.get('license')
            data = profile.objects.create(
                user=request.user,
                Full_Name=Full_Name,
                Address=Address,
                Number=Number,
                driving_L_No=driving_L_No
            )
            data.save()
            messages.success(request, 'Profile created successfully')
            return redirect('profile')
        return render(request, 'create.html', {'profile': Profile})

@login_required
def approve_booking(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Staff only.')
        return redirect('home')
    try:
        booking = Bookcar.objects.get(id=pk)
        booking.status = 'confirmed'
        booking.save()
        messages.success(request, f'Booking #{pk} has been confirmed successfully.')
    except Bookcar.DoesNotExist:
        messages.error(request, 'Booking not found.')
    return redirect('analyscars')
