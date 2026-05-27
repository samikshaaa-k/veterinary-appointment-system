"""
Accounts Views

Views for user authentication:
- User registration
- Login/Logout
- User dashboard
- Admin dashboard
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Sum, Count, Q
from decimal import Decimal

from .forms import UserRegistrationForm, UserLoginForm
from .utils import is_admin
from pets.models import Pet
from bookings.models import Booking
from services.models import Service


def register_view(request):
    """
    Handle user registration.
    Creates a new user account with validation.
    """
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Save phone number to the auto-created UserProfile
            phone = form.cleaned_data.get('phone', '')
            if phone:
                user.profile.phone = phone
                user.profile.save()
            login(request, user)
            messages.success(request, f'Welcome {user.first_name}! Your account has been created successfully.')
            return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """
    Handle user login.
    Authenticates user and redirects to appropriate dashboard.
    """
    # If already logged in as a regular user, go to dashboard
    if request.user.is_authenticated and not request.user.is_staff:
        return redirect('accounts:dashboard')
    
    # If an admin visits the user login page, log them out first
    # so the user portal stays independent from the admin portal
    if request.user.is_authenticated and request.user.is_staff:
        logout(request)
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                # Redirect admin to admin dashboard
                if user.is_staff:
                    return redirect('accounts:admin_dashboard')
                return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    """
    Handle user logout.
    """
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def dashboard_view(request):
    """
    User dashboard showing:
    - User's pets
    - Recent bookings
    - Booking statistics
    """
    user = request.user
    pets = Pet.objects.filter(owner=user)
    bookings = Booking.objects.filter(user=user).select_related('pet', 'service').order_by('-appointment_date')[:5]
    
    # Statistics - single aggregation query instead of 4 separate counts
    stats = Booking.objects.filter(user=user).aggregate(
        total_bookings=Count('id'),
        pending_bookings=Count('id', filter=Q(status='PENDING')),
        approved_bookings=Count('id', filter=Q(status='APPROVED')),
        completed_bookings=Count('id', filter=Q(status='COMPLETED')),
    )
    
    context = {
        'pets': pets,
        'bookings': bookings,
        **stats,
    }
    return render(request, 'accounts/dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def admin_dashboard_view(request):
    """
    Admin dashboard showing:
    - All users
    - All pets
    - All bookings
    - System statistics
    - Revenue statistics
    """
    users = User.objects.filter(is_staff=False).order_by('-date_joined')
    pets = Pet.objects.all().order_by('-id')[:10]
    bookings = Booking.objects.all().select_related('user', 'pet', 'service').order_by('-created_at')[:10]
    services = Service.objects.all()
    
    # Statistics - single aggregation query for all booking counts and revenue
    total_users = User.objects.filter(is_staff=False).count()
    total_pets = Pet.objects.count()
    total_services = Service.objects.count()

    booking_stats = Booking.objects.aggregate(
        total_bookings=Count('id'),
        pending_bookings=Count('id', filter=Q(status='PENDING')),
        approved_bookings=Count('id', filter=Q(status='APPROVED')),
        completed_bookings=Count('id', filter=Q(status='COMPLETED')),
        cancelled_bookings=Count('id', filter=Q(status='CANCELLED')),
        completed_revenue=Sum('service__price', filter=Q(status='COMPLETED')),
        approved_revenue=Sum('service__price', filter=Q(status='APPROVED')),
    )

    completed_booking_revenue = booking_stats['completed_revenue'] or Decimal('0.00')
    approved_booking_revenue = booking_stats['approved_revenue'] or Decimal('0.00')
    total_expected_revenue = completed_booking_revenue + approved_booking_revenue
    
    context = {
        'users': users,
        'pets': pets,
        'bookings': bookings,
        'services': services,
        'total_users': total_users,
        'total_pets': total_pets,
        'total_services': total_services,
        # Booking counts from aggregate
        **booking_stats,
        # Revenue
        'completed_revenue': completed_booking_revenue,
        'approved_revenue': approved_booking_revenue,
        'total_expected_revenue': total_expected_revenue,
    }
    return render(request, 'accounts/admin_dashboard.html', context)
