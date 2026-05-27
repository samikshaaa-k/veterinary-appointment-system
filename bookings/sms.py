"""
SMS Notification Utilities for Bookings

Sends SMS notifications for booking events.
Currently uses console logging (demo mode).
To use a real provider (e.g. Twilio), replace _send_sms() internals.
"""

import logging

logger = logging.getLogger('bookings')


def _get_phone(user):
    """Get the phone number from a user's profile, if available."""
    try:
        phone = user.profile.phone
        return phone if phone else None
    except Exception:
        return None


def _send_sms(phone, message):
    """
    Send an SMS message.

    Demo mode: logs the message to console and log file.
    Production: replace with Twilio / MSG91 / Africa's Talking API call.
    """
    logger.info(f'[SMS → {phone}] {message}')
    print(f'\n📱 SMS Notification → {phone}\n{message}\n')
    return True


def send_booking_confirmation_sms(booking):
    """SMS sent when a new booking is created."""
    phone = _get_phone(booking.user)
    if not phone:
        return False

    message = (
        f"Hi {booking.user.first_name or booking.user.username}! "
        f"Your Fur GroomMed booking #{booking.id} is confirmed.\n"
        f"Pet: {booking.pet.name}\n"
        f"Service: {booking.service.name}\n"
        f"Date: {booking.appointment_date.strftime('%b %d, %Y')} at {booking.formatted_time()}\n"
        f"Status: Pending Approval\n"
        f"We'll notify you once it's approved!"
    )
    return _send_sms(phone, message)


def send_booking_approved_sms(booking):
    """SMS sent when a booking is approved by admin."""
    phone = _get_phone(booking.user)
    if not phone:
        return False

    message = (
        f"Great news, {booking.user.first_name or booking.user.username}! "
        f"Your booking #{booking.id} has been APPROVED.\n"
        f"Pet: {booking.pet.name}\n"
        f"Service: {booking.service.name}\n"
        f"Date: {booking.appointment_date.strftime('%b %d, %Y')} at {booking.formatted_time()}\n"
        f"Please arrive 10 mins early. See you soon!"
    )
    return _send_sms(phone, message)


def send_booking_completed_sms(booking):
    """SMS sent when a booking is marked as completed."""
    phone = _get_phone(booking.user)
    if not phone:
        return False

    message = (
        f"Hi {booking.user.first_name or booking.user.username}! "
        f"Your appointment #{booking.id} for {booking.pet.name} is complete.\n"
        f"Thank you for choosing Fur GroomMed! We hope {booking.pet.name} enjoyed it."
    )
    return _send_sms(phone, message)


def send_booking_cancelled_sms(booking, cancelled_by='user'):
    """SMS sent when a booking is cancelled."""
    phone = _get_phone(booking.user)
    if not phone:
        return False

    if cancelled_by == 'admin':
        message = (
            f"Hi {booking.user.first_name or booking.user.username}, "
            f"your booking #{booking.id} for {booking.pet.name} on "
            f"{booking.appointment_date.strftime('%b %d, %Y')} has been cancelled by our team. "
            f"Please contact us if you have questions."
        )
    else:
        message = (
            f"Hi {booking.user.first_name or booking.user.username}, "
            f"your booking #{booking.id} for {booking.pet.name} on "
            f"{booking.appointment_date.strftime('%b %d, %Y')} has been cancelled as requested."
        )
    return _send_sms(phone, message)
