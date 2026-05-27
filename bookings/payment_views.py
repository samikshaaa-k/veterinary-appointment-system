"""
Payment Views for Fur GroomMed Demo Payment System

This module simulates payment processing for demonstration purposes.
No actual payment processing occurs.

DEMO TEST CARDS (100% Success Rate):
- Visa: 4242 4242 4242 4242
- Mastercard: 5555 5555 5555 4444
- American Express: 3782 822463 10005

Use any future expiry date and any 3-4 digit CVV.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
import random
import string

from .models import Booking
from .payment_models import Payment
from .payment_forms import PaymentForm


# Demo Test Cards - These will always succeed
DEMO_CARDS = {
    '4242424242424242': {
        'type': 'Visa',
        'brand_icon': 'fab fa-cc-visa',
        'color': '#1a1f71'
    },
    '5555555555554444': {
        'type': 'Mastercard',
        'brand_icon': 'fab fa-cc-mastercard',
        'color': '#eb001b'
    },
    '378282246310005': {
        'type': 'American Express',
        'brand_icon': 'fab fa-cc-amex',
        'color': '#006fcf'
    },
}


def get_demo_cards_info():
    """Return demo card information for display."""
    return [
        {
            'number': '4242 4242 4242 4242',
            'type': 'Visa',
            'icon': 'fab fa-cc-visa',
            'color': '#1a1f71'
        },
        {
            'number': '5555 5555 5555 4444',
            'type': 'Mastercard',
            'icon': 'fab fa-cc-mastercard',
            'color': '#eb001b'
        },
        {
            'number': '3782 822463 10005',
            'type': 'American Express',
            'icon': 'fab fa-cc-amex',
            'color': '#006fcf'
        },
    ]


def validate_demo_card(card_number):
    """
    Validate if the card is a valid demo test card.
    Returns card info if valid, None otherwise.
    """
    # Remove spaces and dashes
    clean_number = card_number.replace(' ', '').replace('-', '')
    return DEMO_CARDS.get(clean_number)


def generate_transaction_id():
    """Generate a random transaction ID for demo purposes."""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"TXN-{timestamp}-{random_str}"


@login_required
def payment_page_view(request, booking_id):
    """
    Display payment page for a booking.
    
    This view shows the payment form and booking details.
    Includes demo test card information for testing.
    """
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    
    # Check if booking already has a payment
    if hasattr(booking, 'payment') and booking.payment.is_successful():
        messages.info(request, 'This booking has already been paid for.')
        return redirect('bookings:booking_detail', pk=booking.id)
    
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            return process_payment(request, booking, form.cleaned_data)
    else:
        form = PaymentForm()
    
    context = {
        'booking': booking,
        'form': form,
        'amount': booking.service.price,
        'demo_cards': get_demo_cards_info(),  # Add demo cards for display
    }
    return render(request, 'bookings/payment_page.html', context)


def process_payment(request, booking, payment_data):
    """
    Process demo payment (simulate payment processing).
    
    This function simulates payment processing without actual transactions.
    For CARD payments, only demo test cards will be accepted (100% success).
    
    Demo Cards:
    - Visa: 4242 4242 4242 4242
    - Mastercard: 5555 5555 5555 4444
    - American Express: 3782 822463 10005
    """
    payment_method = payment_data['payment_method']
    
    # Generate transaction ID
    transaction_id = generate_transaction_id()
    
    # Extract payment details based on method
    card_last_four = ''
    cardholder_name = ''
    notes = ''
    card_info = None
    is_valid_payment = False
    
    if payment_method == 'CARD':
        card_number = payment_data.get('card_number', '').replace(' ', '').replace('-', '')
        card_last_four = card_number[-4:] if len(card_number) >= 4 else '0000'
        cardholder_name = payment_data.get('cardholder_name', '')
        
        # Validate demo card
        card_info = validate_demo_card(card_number)
        if card_info:
            is_valid_payment = True
            notes = f"{card_info['type']} Demo Card - {payment_data.get('expiry_month')}/{payment_data.get('expiry_year')}"
        else:
            # Invalid card - not a demo test card
            messages.error(
                request,
                'Invalid card number. Please use one of the demo test cards shown on the page.'
            )
            return redirect('bookings:payment_page', booking_id=booking.id)
    
    elif payment_method == 'UPI':
        is_valid_payment = True
        upi_id = payment_data.get('upi_id', '')
        notes = f"UPI Payment - {upi_id}"
    
    elif payment_method == 'NETBANKING':
        is_valid_payment = True
        bank_name = payment_data.get('bank_name', '')
        notes = f"Net Banking - {bank_name}"
    
    elif payment_method == 'WALLET':
        is_valid_payment = True
        wallet_type = payment_data.get('wallet_type', '')
        wallet_phone = payment_data.get('wallet_phone', '')
        notes = f"{wallet_type} Wallet - {wallet_phone}"
    
    elif payment_method == 'CASH':
        is_valid_payment = True
        notes = "Cash on Arrival - Pay at the service location"
    
    # Process valid payment (100% success rate for valid demo payments)
    if is_valid_payment:
        status = 'COMPLETED' if payment_method != 'CASH' else 'PENDING'
        
        # Delete any previous failed payment for this booking
        Payment.objects.filter(booking=booking, status='FAILED').delete()
        
        # Create or update payment record
        payment, created = Payment.objects.update_or_create(
            booking=booking,
            defaults={
                'user': request.user,
                'transaction_id': transaction_id,
                'amount': booking.service.price,
                'payment_method': payment_method,
                'status': status,
                'card_last_four': card_last_four,
                'cardholder_name': cardholder_name,
                'notes': notes,
                'completed_date': timezone.now() if status == 'COMPLETED' else None,
            }
        )
        
        # Update booking status if payment is completed
        if status == 'COMPLETED' and booking.status == 'PENDING':
            booking.status = 'APPROVED'
            booking.save(update_fields=['status', 'updated_at'])
        
        messages.success(
            request,
            f'Payment successful! Transaction ID: {transaction_id}'
        )
        return redirect('bookings:payment_success', booking_id=booking.id)
    
    # This shouldn't be reached, but handle it just in case
    messages.error(
        request,
        'Payment could not be processed. Please try again.'
    )
    return redirect('bookings:payment_page', booking_id=booking.id)


@login_required
def payment_success_view(request, booking_id):
    """
    Display payment success page.
    """
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    
    if not hasattr(booking, 'payment'):
        messages.warning(request, 'No payment found for this booking.')
        return redirect('bookings:booking_detail', pk=booking.id)
    
    payment = booking.payment
    
    context = {
        'booking': booking,
        'payment': payment,
    }
    return render(request, 'bookings/payment_success.html', context)


@login_required
def payment_history_view(request):
    """
    View user's payment history.
    """
    payments = Payment.objects.filter(user=request.user).select_related('booking', 'booking__service', 'booking__pet')
    
    context = {
        'payments': payments,
    }
    return render(request, 'bookings/payment_history.html', context)
