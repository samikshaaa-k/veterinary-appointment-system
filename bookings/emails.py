"""
Booking Email Notifications

Utility functions for sending booking-related emails.
"""

from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
import logging

logger = logging.getLogger('bookings')


def send_booking_confirmation_email(booking):
    """
    Send email confirmation when a booking is created.
    
    Args:
        booking: Booking instance
    """
    subject = f'Booking Confirmation - Fur GroomMed #{booking.id}'
    
    context = {
        'booking': booking,
        'user': booking.user,
        'pet': booking.pet,
        'service': booking.service,
    }
    
    # Render email templates
    html_message = render_to_string('bookings/emails/booking_confirmation.html', context)
    plain_message = render_to_string('bookings/emails/booking_confirmation.txt', context)
    
    try:
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[booking.user.email],
            html_message=html_message,
            fail_silently=False,
        )
        logger.info(f'Booking confirmation email sent for booking #{booking.id}')
        return True
    except Exception as e:
        logger.error(f'Failed to send booking confirmation email for #{booking.id}: {e}')
        return False


def send_booking_approved_email(booking):
    """
    Send email notification when a booking is approved.
    
    Args:
        booking: Booking instance
    """
    subject = f'Booking Approved - Fur GroomMed #{booking.id}'
    
    context = {
        'booking': booking,
        'user': booking.user,
        'pet': booking.pet,
        'service': booking.service,
    }
    
    html_message = render_to_string('bookings/emails/booking_approved.html', context)
    plain_message = render_to_string('bookings/emails/booking_approved.txt', context)
    
    try:
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[booking.user.email],
            html_message=html_message,
            fail_silently=False,
        )
        logger.info(f'Booking approved email sent for booking #{booking.id}')
        return True
    except Exception as e:
        logger.error(f'Failed to send booking approved email for #{booking.id}: {e}')
        return False


def send_booking_cancelled_email(booking, cancelled_by='user'):
    """
    Send email notification when a booking is cancelled.
    
    Args:
        booking: Booking instance
        cancelled_by: 'user' or 'admin'
    """
    subject = f'Booking Cancelled - Fur GroomMed #{booking.id}'
    
    context = {
        'booking': booking,
        'user': booking.user,
        'pet': booking.pet,
        'service': booking.service,
        'cancelled_by': cancelled_by,
    }
    
    html_message = render_to_string('bookings/emails/booking_cancelled.html', context)
    plain_message = render_to_string('bookings/emails/booking_cancelled.txt', context)
    
    try:
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[booking.user.email],
            html_message=html_message,
            fail_silently=False,
        )
        logger.info(f'Booking cancellation email sent for booking #{booking.id}')
        return True
    except Exception as e:
        logger.error(f'Failed to send booking cancellation email for #{booking.id}: {e}')
        return False
