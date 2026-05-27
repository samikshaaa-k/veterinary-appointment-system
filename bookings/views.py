"""
Bookings Views

Views for booking management:
- Create booking
- View booking history
- Cancel booking
- Admin booking management
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import HttpResponseForbidden, JsonResponse
from django.db.models import Q
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from datetime import date
import logging

from .models import Booking
from .forms import BookingForm, AdminBookingStatusForm
from .emails import (
    send_booking_confirmation_email,
    send_booking_approved_email,
    send_booking_cancelled_email,
)
from .sms import (
    send_booking_confirmation_sms,
    send_booking_approved_sms,
    send_booking_completed_sms,
    send_booking_cancelled_sms,
)
from pets.models import Pet, MedicalRecord
from services.models import Service
from accounts.utils import is_admin

logger = logging.getLogger('bookings')


@login_required
def booking_create_view(request):
    """
    Create a new booking.
    User must have at least one pet registered.
    """
    user = request.user
    
    # Check if user has any pets
    if not Pet.objects.filter(owner=user).exists():
        messages.warning(request, 'Please add a pet first before making a booking.')
        return redirect('pets:pet_add')
    
    if request.method == 'POST':
        form = BookingForm(request.POST, user=user)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = user
            try:
                booking.save()
                logger.info(f'Booking created: #{booking.id} by user {user.username}')
                # Send email & SMS notifications
                send_booking_confirmation_email(booking)
                send_booking_confirmation_sms(booking)
                # Redirect to success page instead of booking list
                return redirect('bookings:booking_success', pk=booking.id)
            except ValidationError as e:
                logger.warning(f'Booking validation error for user {user.username}: {e}')
                messages.error(request, str(e))
            except Exception as e:
                logger.error(f'Unexpected error creating booking for user {user.username}: {e}')
                messages.error(request, 'An unexpected error occurred. Please try again.')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        # Pre-select service if passed in URL
        service_id = request.GET.get('service')
        initial = {}
        if service_id:
            try:
                service = Service.objects.get(pk=service_id, is_active=True)
                initial['service'] = service
            except Service.DoesNotExist:
                pass
        form = BookingForm(user=user, initial=initial)
    
    return render(request, 'bookings/booking_form.html', {
        'form': form,
        'title': 'Book Appointment'
    })


@login_required
def booking_success_view(request, pk):
    """
    Display booking success confirmation page.
    Shows booking details after successful creation.
    """
    booking = get_object_or_404(
        Booking.objects.select_related('pet', 'service', 'user'),
        pk=pk,
        user=request.user
    )
    return render(request, 'bookings/booking_success.html', {'booking': booking})


@login_required
def booking_list_view(request):
    """
    View user's booking history.
    Shows all bookings with filtering options.
    """
    user = request.user
    bookings = Booking.objects.filter(user=user).select_related('pet', 'service', 'user')
    
    # Filter by status
    status_filter = request.GET.get('status')
    if status_filter:
        bookings = bookings.filter(status=status_filter)
    
    # Filter by date range
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    if date_from:
        bookings = bookings.filter(appointment_date__gte=date_from)
    if date_to:
        bookings = bookings.filter(appointment_date__lte=date_to)
    
    # Pagination
    paginator = Paginator(bookings, 10)  # Show 10 bookings per page
    page = request.GET.get('page')
    try:
        bookings_page = paginator.page(page)
    except PageNotAnInteger:
        bookings_page = paginator.page(1)
    except EmptyPage:
        bookings_page = paginator.page(paginator.num_pages)
    
    context = {
        'bookings': bookings_page,
        'status_choices': Booking.STATUS_CHOICES,
        'current_status': status_filter,
    }
    return render(request, 'bookings/booking_list.html', context)


@login_required
def booking_detail_view(request, pk):
    """
    View details of a specific booking.
    """
    booking = get_object_or_404(
        Booking.objects.select_related('pet', 'service', 'user', 'preferred_staff'),
        pk=pk
    )
    
    # Check if user owns this booking
    if booking.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("You don't have permission to view this booking.")
    
    return render(request, 'bookings/booking_detail.html', {'booking': booking})


@login_required
def booking_cancel_view(request, pk):
    """
    Cancel a booking.
    Only pending or approved bookings can be cancelled.
    """
    booking = get_object_or_404(Booking, pk=pk)
    
    # Check if user owns this booking
    if booking.user != request.user:
        return HttpResponseForbidden("You don't have permission to cancel this booking.")
    
    # Check if booking can be cancelled
    if not booking.can_be_cancelled():
        messages.error(request, 'This booking cannot be cancelled.')
        return redirect('bookings:booking_list')
    
    if request.method == 'POST':
        booking.status = 'CANCELLED'
        booking.save(update_fields=['status', 'updated_at'])
        # Send cancellation notifications
        send_booking_cancelled_email(booking, cancelled_by='user')
        send_booking_cancelled_sms(booking, cancelled_by='user')
        messages.success(request, f'Booking #{booking.id} has been cancelled.')
        return redirect('bookings:booking_list')
    
    return render(request, 'bookings/booking_confirm_cancel.html', {'booking': booking})


# Admin views
@login_required
@user_passes_test(is_admin)
def admin_booking_list_view(request):
    """
    Admin view to list all bookings with filtering.
    """
    bookings = Booking.objects.all().select_related('user', 'pet', 'service')
    
    # Filter by status
    status_filter = request.GET.get('status')
    if status_filter:
        bookings = bookings.filter(status=status_filter)
    
    # Filter by date
    date_filter = request.GET.get('date')
    if date_filter:
        bookings = bookings.filter(appointment_date=date_filter)
    
    # Search by user or pet name
    search = request.GET.get('search')
    if search:
        bookings = bookings.filter(
            Q(user__username__icontains=search) |
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(pet__name__icontains=search)
        )
    
    # Pagination
    paginator = Paginator(bookings, 15)  # Show 15 bookings per page for admin
    page = request.GET.get('page')
    try:
        bookings_page = paginator.page(page)
    except PageNotAnInteger:
        bookings_page = paginator.page(1)
    except EmptyPage:
        bookings_page = paginator.page(paginator.num_pages)
    
    context = {
        'bookings': bookings_page,
        'status_choices': Booking.STATUS_CHOICES,
        'current_status': status_filter,
    }
    return render(request, 'bookings/admin_booking_list.html', context)


@login_required
@user_passes_test(is_admin)
def admin_booking_detail_view(request, pk):
    """
    Admin view to see booking details and update status.
    """
    booking = get_object_or_404(Booking, pk=pk)
    
    if request.method == 'POST':
        form = AdminBookingStatusForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, f'Booking #{booking.id} has been updated.')
            return redirect('bookings:admin_booking_list')
    else:
        form = AdminBookingStatusForm(instance=booking)
    
    return render(request, 'bookings/admin_booking_detail.html', {
        'booking': booking,
        'form': form
    })


@login_required
@user_passes_test(is_admin)
def admin_booking_approve_view(request, pk):
    """
    Quick action to approve a booking. Requires POST to prevent CSRF-via-link.
    """
    if request.method != 'POST':
        return HttpResponseForbidden('POST required.')
    booking = get_object_or_404(
        Booking.objects.select_related('pet', 'service', 'user'),
        pk=pk,
    )
    booking.status = 'APPROVED'
    booking.save(update_fields=['status', 'updated_at'])
    # Send approval notifications
    send_booking_approved_email(booking)
    send_booking_approved_sms(booking)
    messages.success(request, f'Booking #{booking.id} has been approved.')
    return redirect('bookings:admin_booking_list')


@login_required
@user_passes_test(is_admin)
def admin_booking_complete_view(request, pk):
    """
    Quick action to mark a booking as completed.
    Auto-creates a medical record and schedules next recurring booking.
    Requires POST.
    """
    if request.method != 'POST':
        return HttpResponseForbidden('POST required.')
    booking = get_object_or_404(
        Booking.objects.select_related('pet', 'service', 'user'),
        pk=pk
    )
    booking.status = 'COMPLETED'
    booking.save(update_fields=['status', 'updated_at'])

    # Auto-create medical record for the pet
    record_type = 'GROOMING' if booking.service.category == 'GROOMING' else 'CHECKUP'
    MedicalRecord.objects.create(
        pet=booking.pet,
        booking=booking,
        record_type=record_type,
        title=f"{booking.service.name} - Completed",
        description=f"Appointment on {booking.appointment_date} at {booking.formatted_time()}. "
                    f"Service: {booking.service.name}.",
        vet_notes=booking.admin_notes,
        date=booking.appointment_date,
        created_by=request.user,
    )
    logger.info(f'Medical record auto-created for booking #{booking.id}')

    # Auto-create next recurring booking if applicable
    if booking.is_recurring():
        next_date = booking.get_next_date()
        if next_date:
            # Check slot availability before creating
            slot_taken = Booking.objects.filter(
                appointment_date=next_date,
                appointment_time=booking.appointment_time,
                service=booking.service,
            ).exclude(status='CANCELLED').exists()
            if not slot_taken:
                next_booking = Booking(
                    user=booking.user,
                    pet=booking.pet,
                    service=booking.service,
                    preferred_staff=booking.preferred_staff,
                    appointment_date=next_date,
                    appointment_time=booking.appointment_time,
                    recurring_frequency=booking.recurring_frequency,
                    parent_booking=booking.parent_booking or booking,
                    notes=booking.notes,
                )
                try:
                    next_booking.save()
                    messages.info(
                        request,
                        f'Next recurring appointment auto-created for {next_date}.'
                    )
                    logger.info(f'Recurring booking #{next_booking.id} created from #{booking.id}')
                except Exception as e:
                    logger.warning(f'Could not create recurring booking from #{booking.id}: {e}')
            else:
                messages.warning(
                    request,
                    f'Next recurring slot ({next_date}) is already booked. Please schedule manually.'
                )

    # Send completion notifications
    send_booking_completed_sms(booking)
    messages.success(request, f'Booking #{booking.id} has been marked as completed.')
    return redirect('bookings:admin_booking_list')


@login_required
@user_passes_test(is_admin)
def admin_booking_cancel_view(request, pk):
    """
    Quick action to cancel a booking. Requires POST.
    """
    if request.method != 'POST':
        return HttpResponseForbidden('POST required.')
    booking = get_object_or_404(
        Booking.objects.select_related('pet', 'service', 'user'),
        pk=pk,
    )
    booking.status = 'CANCELLED'
    booking.save(update_fields=['status', 'updated_at'])
    # Send cancellation notifications
    send_booking_cancelled_email(booking, cancelled_by='admin')
    send_booking_cancelled_sms(booking, cancelled_by='admin')
    messages.success(request, f'Booking #{booking.id} has been cancelled.')
    return redirect('bookings:admin_booking_list')


@login_required
def check_availability(request):
    """
    AJAX endpoint to check slot availability.
    Returns available time slots for a given date and service.
    Requires authentication to prevent unauthorized probing.
    """
    if request.method == 'GET':
        date_str = request.GET.get('date')
        service_id = request.GET.get('service')
        
        if not date_str or not service_id:
            return JsonResponse({'error': 'Missing parameters'}, status=400)
        
        # Get all booked times for the given date and service
        booked_times = Booking.objects.filter(
            appointment_date=date_str,
            service_id=service_id
        ).exclude(status='CANCELLED').values_list('appointment_time', flat=True)
        
        # Get available times
        available_times = [
            {'value': time[0], 'display': time[1]}
            for time in Booking.TIME_CHOICES
            if time[0] not in booked_times
        ]
        
        return JsonResponse({'available_times': available_times})
    
    return JsonResponse({'error': 'Invalid method'}, status=405)
