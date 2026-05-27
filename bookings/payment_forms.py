"""
Payment Forms for Fur GroomMed Demo Payment System
"""

from django import forms
from .payment_models import Payment


class PaymentForm(forms.Form):
    """
    Demo Payment Form for simulating payment processing.
    
    This form collects payment information but doesn't actually process payments.
    Perfect for demonstration purposes.
    """
    
    payment_method = forms.ChoiceField(
        choices=Payment.PAYMENT_METHOD_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        initial='CARD',
        label='Payment Method'
    )
    
    cardholder_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'John Doe'
        }),
        label='Cardholder Name'
    )
    
    card_number = forms.CharField(
        max_length=19,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '1234 5678 9012 3456',
            'pattern': '[0-9 ]+',
            'maxlength': '19'
        }),
        label='Card Number'
    )
    
    expiry_month = forms.ChoiceField(
        choices=[(str(i).zfill(2), str(i).zfill(2)) for i in range(1, 13)],
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Expiry Month'
    )
    
    expiry_year = forms.ChoiceField(
        choices=[(str(i), str(i)) for i in range(2026, 2036)],
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Expiry Year'
    )
    
    cvv = forms.CharField(
        max_length=4,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '123',
            'pattern': '[0-9]+',
            'maxlength': '4'
        }),
        label='CVV'
    )
    
    # For UPI demo
    upi_id = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'yourname@upi'
        }),
        label='UPI ID'
    )
    
    # For Net Banking demo
    bank_name = forms.ChoiceField(
        choices=[
            ('', 'Select Bank'),
            ('SBI', 'State Bank of India'),
            ('HDFC', 'HDFC Bank'),
            ('ICICI', 'ICICI Bank'),
            ('AXIS', 'Axis Bank'),
            ('KOTAK', 'Kotak Mahindra Bank'),
            ('PNB', 'Punjab National Bank'),
            ('BOB', 'Bank of Baroda'),
            ('OTHER', 'Other Bank'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Select Bank'
    )
    
    # For Digital Wallet demo
    wallet_type = forms.ChoiceField(
        choices=[
            ('', 'Select Wallet'),
            ('PAYTM', 'Paytm'),
            ('PHONEPE', 'PhonePe'),
            ('GPAY', 'Google Pay'),
            ('AMAZONPAY', 'Amazon Pay'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Select Wallet'
    )
    
    wallet_phone = forms.CharField(
        max_length=15,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+91 98765 43210'
        }),
        label='Mobile Number'
    )
    
    def clean(self):
        cleaned_data = super().clean()
        payment_method = cleaned_data.get('payment_method')
        
        # Validate based on payment method
        if payment_method == 'CARD':
            if not cleaned_data.get('cardholder_name'):
                self.add_error('cardholder_name', 'Cardholder name is required for card payments.')
            if not cleaned_data.get('card_number'):
                self.add_error('card_number', 'Card number is required.')
            if not cleaned_data.get('cvv'):
                self.add_error('cvv', 'CVV is required.')
        
        elif payment_method == 'UPI':
            if not cleaned_data.get('upi_id'):
                self.add_error('upi_id', 'UPI ID is required.')
        
        elif payment_method == 'NETBANKING':
            if not cleaned_data.get('bank_name'):
                self.add_error('bank_name', 'Please select a bank.')
        
        elif payment_method == 'WALLET':
            if not cleaned_data.get('wallet_type'):
                self.add_error('wallet_type', 'Please select a wallet.')
            if not cleaned_data.get('wallet_phone'):
                self.add_error('wallet_phone', 'Mobile number is required.')
        
        return cleaned_data
