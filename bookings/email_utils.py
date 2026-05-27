"""
Email notification utilities for bookings.

Functions to send email notifications for:
- Booking confirmation
- Booking status updates (approved, completed, cancelled)
- Appointment reminders
"""

from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.html import strip_tags
import logging

logger = logging.getLogger('bookings')


def send_booking_confirmation_email(booking):
    """
    Send booking confirmation email to user when a new booking is created.
    
    Args:
        booking: Booking instance
    """
    try:
        subject = f'Booking Confirmation - #{booking.id} | Fur GroomMed'
        
        context = {
            'booking': booking,
            'user': booking.user,
            'pet': booking.pet,
            'service': booking.service,
        }
        
        # Render email template (you can create templates later)
        message = f"""
Dear {booking.user.get_full_name() or booking.user.username},

Thank you for booking with Fur GroomMed!

Booking Details:
----------------
Booking ID: #{booking.id}
Pet: {booking.pet.name}
Service: {booking.service.name}
Date: {booking.appointment_date.strftime('%B %d, %Y')}
Time: {booking.formatted_time()}
Status: {booking.get_status_display()}

We have received your appointment request and will review it shortly.
You will receive another email once your booking is approved.

If you have any questions, please contact us.

Best regards,
Fur GroomMed Team
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [booking.user.email],
            fail_silently=False,
        )
        
        logger.info(f'Booking confirmation email sent for booking #{booking.id}')
        return True
        
    except Exception as e:
        logger.error(f'Failed to send booking confirmation email for #{booking.id}: {e}')
        return False


def send_booking_status_update_email(booking, old_status, new_status):
    """
    Send email notification when booking status changes.
    
    Args:
        booking: Booking instance
        old_status: Previous status
        new_status: New status
    """
    try:
        status_messages = {
            'APPROVED': 'approved',
            'COMPLETED': 'marked as completed',
            'CANCELLED': 'cancelled',
        }
        
        if new_status not in status_messages:
            return False
        
        subject = f'Booking {status_messages[new_status]} - #{booking.id} | Fur GroomMed'
        
        message = f"""
Dear {booking.user.get_full_name() or booking.user.username},

Your booking status has been updated.

Booking Details:
----------------
Booking ID: #{booking.id}
Pet: {booking.pet.name}
Service: {booking.service.name}
Date: {booking.appointment_date.strftime('%B %d, %Y')}
Time: {booking.formatted_time()}
Previous Status: {old_status}
Current Status: {new_status}

"""
        
        if new_status == 'APPROVED':
            message += """
Great news! Your booking has been approved.
Please arrive 5-10 minutes before your scheduled time.

"""
        elif new_status == 'COMPLETED':
            message += """
Thank you for choosing Fur GroomMed!
We hope your pet enjoyed our service. We'd love to see you again!

"""
        elif new_status == 'CANCELLED':
            message += """
Your booking has been cancelled.
If you have any questions, please contact us.

"""
        
        message += """
Best regards,
Fur GroomMed Team
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [booking.user.email],
            fail_silently=False,
        )
        
        logger.info(f'Status update email sent for booking #{booking.id}: {old_status} -> {new_status}')
        return True
        
    except Exception as e:
        logger.error(f'Failed to send status update email for #{booking.id}: {e}')
        return False


def send_appointment_reminder_email(booking):
    """
    Send appointment reminder email 24 hours before the appointment.
    
    This would typically be called by a scheduled task (Celery/Cron).
    
    Args:
        booking: Booking instance
    """
    try:
        subject = f'Appointment Reminder - Tomorrow | Fur GroomMed'
        
        message = f"""
Dear {booking.user.get_full_name() or booking.user.username},

This is a friendly reminder about your upcoming appointment.

Appointment Details:
-------------------
Booking ID: #{booking.id}
Pet: {booking.pet.name}
Service: {booking.service.name}
Date: {booking.appointment_date.strftime('%B %d, %Y')}
Time: {booking.formatted_time()}

Please arrive 5-10 minutes before your scheduled time.

If you need to reschedule or cancel, please contact us as soon as possible.

Looking forward to seeing you and {booking.pet.name}!

Best regards,
Fur GroomMed Team
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [booking.user.email],
            fail_silently=False,
        )
        
        logger.info(f'Reminder email sent for booking #{booking.id}')
        return True
        
    except Exception as e:
        logger.error(f'Failed to send reminder email for #{booking.id}: {e}')
        return False
