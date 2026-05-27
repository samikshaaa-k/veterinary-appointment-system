"""
Accounts Utilities

Shared utility functions for authentication and authorization.
"""


def is_admin(user):
    """
    Check if user is admin/staff.
    
    Used with @user_passes_test decorator for admin-only views.
    
    Args:
        user: Django User object
        
    Returns:
        bool: True if user is staff/admin, False otherwise
    """
    return user.is_staff
