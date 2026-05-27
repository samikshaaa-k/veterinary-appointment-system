"""
Tests for Accounts Views.

Comprehensive tests for:
- User registration
- User login/logout
- User dashboard
- Admin dashboard access control
"""

import pytest
from django.urls import reverse
from django.contrib.auth.models import User


@pytest.mark.django_db
class TestUserRegistration:
    """Test cases for user registration."""
    
    def test_registration_page_loads(self, client):
        """Test that registration page loads successfully."""
        url = reverse('accounts:register')
        response = client.get(url)
        assert response.status_code == 200
        assert 'form' in response.context
    
    def test_successful_registration(self, client):
        """Test that a user can register successfully."""
        url = reverse('accounts:register')
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'SecurePass123!',
            'password2': 'SecurePass123!',
        }
        response = client.post(url, data)
        
        # Should redirect to dashboard after successful registration
        assert response.status_code == 302
        
        # User should be created
        assert User.objects.filter(username='newuser').exists()
        
        # User should be logged in
        user = User.objects.get(username='newuser')
        assert user.first_name == 'New'
        assert user.email == 'newuser@example.com'
    
    def test_registration_password_mismatch(self, client):
        """Test that mismatched passwords fail validation."""
        url = reverse('accounts:register')
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'SecurePass123!',
            'password2': 'DifferentPass123!',
        }
        response = client.post(url, data)
        
        # Should stay on same page with errors
        assert response.status_code == 200
        assert 'form' in response.context
        assert response.context['form'].errors
    
    def test_registration_duplicate_username(self, client, user):
        """Test that duplicate usernames are rejected."""
        url = reverse('accounts:register')
        data = {
            'username': user.username,  # Use existing user's username
            'email': 'different@example.com',
            'first_name': 'Another',
            'last_name': 'User',
            'password1': 'SecurePass123!',
            'password2': 'SecurePass123!',
        }
        response = client.post(url, data)
        
        # Should stay on same page with errors
        assert response.status_code == 200
        assert 'username' in response.context['form'].errors
    
    def test_authenticated_user_redirected_from_registration(self, client, user):
        """Test that authenticated users are redirected from registration."""
        client.force_login(user)
        url = reverse('accounts:register')
        response = client.get(url)
        
        # Should redirect to dashboard
        assert response.status_code == 302


@pytest.mark.django_db
class TestUserLogin:
    """Test cases for user login."""
    
    def test_login_page_loads(self, client):
        """Test that login page loads successfully."""
        url = reverse('accounts:login')
        response = client.get(url)
        assert response.status_code == 200
        assert 'form' in response.context
    
    def test_successful_login(self, client, user):
        """Test that a user can login successfully."""
        url = reverse('accounts:login')
        data = {
            'username': 'testuser',
            'password': 'testpass123',
        }
        response = client.post(url, data)
        
        # Should redirect after successful login
        assert response.status_code == 302
    
    def test_login_invalid_credentials(self, client, user):
        """Test that invalid credentials fail."""
        url = reverse('accounts:login')
        data = {
            'username': 'testuser',
            'password': 'wrongpassword',
        }
        response = client.post(url, data)
        
        # Should stay on same page
        assert response.status_code == 200
    
    def test_authenticated_user_redirected_from_login(self, client, user):
        """Test that authenticated users are redirected from login."""
        client.force_login(user)
        url = reverse('accounts:login')
        response = client.get(url)
        
        # Should redirect to dashboard
        assert response.status_code == 302


@pytest.mark.django_db
class TestUserLogout:
    """Test cases for user logout."""
    
    def test_logout(self, client, user):
        """Test that a user can logout successfully."""
        client.force_login(user)
        url = reverse('accounts:logout')
        response = client.get(url)
        
        # Should redirect to home
        assert response.status_code == 302


@pytest.mark.django_db
class TestUserDashboard:
    """Test cases for user dashboard."""
    
    def test_dashboard_requires_login(self, client):
        """Test that dashboard requires authentication."""
        url = reverse('accounts:dashboard')
        response = client.get(url)
        
        # Should redirect to login
        assert response.status_code == 302
        assert 'login' in response.url
    
    def test_dashboard_accessible_when_logged_in(self, client, user):
        """Test that logged in users can access dashboard."""
        client.force_login(user)
        url = reverse('accounts:dashboard')
        response = client.get(url)
        
        assert response.status_code == 200
    
    def test_dashboard_shows_user_statistics(self, client, user, pet, booking):
        """Test that dashboard shows correct statistics."""
        client.force_login(user)
        url = reverse('accounts:dashboard')
        response = client.get(url)
        
        assert response.status_code == 200
        assert 'total_bookings' in response.context
        assert 'pets' in response.context


@pytest.mark.django_db
class TestAdminDashboard:
    """Test cases for admin dashboard."""
    
    def test_admin_dashboard_requires_staff(self, client, user):
        """Test that admin dashboard requires staff status."""
        client.force_login(user)
        url = reverse('accounts:admin_dashboard')
        response = client.get(url)
        
        # Non-staff should be redirected
        assert response.status_code == 302
    
    def test_admin_dashboard_accessible_to_staff(self, client, admin_user):
        """Test that staff can access admin dashboard."""
        client.force_login(admin_user)
        url = reverse('accounts:admin_dashboard')
        response = client.get(url)
        
        assert response.status_code == 200
    
    def test_admin_dashboard_shows_statistics(self, client, admin_user, user, pet, booking):
        """Test that admin dashboard shows system statistics."""
        client.force_login(admin_user)
        url = reverse('accounts:admin_dashboard')
        response = client.get(url)
        
        assert response.status_code == 200
        assert 'total_users' in response.context
        assert 'total_pets' in response.context
        assert 'total_bookings' in response.context
        assert 'completed_revenue' in response.context


@pytest.mark.django_db
class TestBookingViews:
    """Test cases for booking views."""
    
    def test_booking_list_requires_login(self, client):
        """Test that booking list requires authentication."""
        url = reverse('bookings:booking_list')
        response = client.get(url)
        
        assert response.status_code == 302
        assert 'login' in response.url
    
    def test_booking_list_accessible_when_logged_in(self, client, user):
        """Test that logged in users can access booking list."""
        client.force_login(user)
        url = reverse('bookings:booking_list')
        response = client.get(url)
        
        assert response.status_code == 200
    
    def test_booking_create_requires_pet(self, client, user):
        """Test that booking creation requires at least one pet."""
        client.force_login(user)
        url = reverse('bookings:booking_create')
        response = client.get(url)
        
        # Should redirect to pet add page
        assert response.status_code == 302
        assert 'pet' in response.url.lower()
    
    def test_booking_create_accessible_with_pet(self, client, user, pet):
        """Test that users with pets can access booking creation."""
        client.force_login(user)
        url = reverse('bookings:booking_create')
        response = client.get(url)
        
        assert response.status_code == 200
        assert 'form' in response.context
    
    def test_booking_detail_only_owner_can_view(self, client, user, booking):
        """Test that only the owner can view booking details."""
        # Create another user
        other_user = User.objects.create_user(
            username='otheruser',
            password='otherpass123'
        )
        
        client.force_login(other_user)
        url = reverse('bookings:booking_detail', kwargs={'pk': booking.pk})
        response = client.get(url)
        
        # Should be forbidden
        assert response.status_code == 403
    
    def test_booking_detail_owner_can_view(self, client, user, booking):
        """Test that the owner can view their booking details."""
        client.force_login(user)
        url = reverse('bookings:booking_detail', kwargs={'pk': booking.pk})
        response = client.get(url)
        
        assert response.status_code == 200
        assert response.context['booking'] == booking


@pytest.mark.django_db
class TestServiceViews:
    """Test cases for service views."""
    
    def test_service_list_public(self, client, service):
        """Test that service list is publicly accessible."""
        url = reverse('services:service_list')
        response = client.get(url)
        
        assert response.status_code == 200
    
    def test_service_detail_public(self, client, service):
        """Test that service detail is publicly accessible."""
        url = reverse('services:service_detail', kwargs={'pk': service.pk})
        response = client.get(url)
        
        assert response.status_code == 200


@pytest.mark.django_db
class TestPetViews:
    """Test cases for pet views."""
    
    def test_pet_list_requires_login(self, client):
        """Test that pet list requires authentication."""
        url = reverse('pets:pet_list')
        response = client.get(url)
        
        assert response.status_code == 302
        assert 'login' in response.url
    
    def test_pet_list_accessible_when_logged_in(self, client, user):
        """Test that logged in users can access pet list."""
        client.force_login(user)
        url = reverse('pets:pet_list')
        response = client.get(url)
        
        assert response.status_code == 200
    
    def test_pet_add_requires_login(self, client):
        """Test that pet addition requires authentication."""
        url = reverse('pets:pet_add')
        response = client.get(url)
        
        assert response.status_code == 302
