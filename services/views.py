"""
Services Views

Views for service management:
- Public service listing
- Admin CRUD operations
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from django.db import models

from .models import Service
from .staff_models import Staff
from .forms import ServiceForm
from accounts.utils import is_admin


def service_list_view(request):
    """
    Public view to list all active services.
    Groups services by category (Grooming, Veterinary).
    """
    grooming_services = Service.objects.filter(category='GROOMING', is_active=True)
    veterinary_services = Service.objects.filter(category='VETERINARY', is_active=True)
    
    context = {
        'grooming_services': grooming_services,
        'veterinary_services': veterinary_services,
    }
    return render(request, 'services/service_list.html', context)


def service_detail_view(request, pk):
    """
    View details of a specific service.
    """
    service = get_object_or_404(Service, pk=pk, is_active=True)
    return render(request, 'services/service_detail.html', {'service': service})


def staff_list_view(request):
    """
    Public view to list all active staff members.
    Groups staff by role (Veterinarians, Groomers, etc.).
    """
    veterinarians = Staff.objects.filter(role='VETERINARIAN', is_active=True).prefetch_related('services')
    groomers = Staff.objects.filter(role='GROOMER', is_active=True).prefetch_related('services')
    assistants = Staff.objects.filter(role='ASSISTANT', is_active=True).prefetch_related('services')
    
    context = {
        'veterinarians': veterinarians,
        'groomers': groomers,
        'assistants': assistants,
    }
    return render(request, 'services/staff_list.html', context)


def staff_detail_view(request, pk):
    """
    View details of a specific staff member.
    """
    staff = get_object_or_404(Staff, pk=pk, is_active=True)
    return render(request, 'services/staff_detail.html', {'staff': staff})


# Admin-only views
@login_required
@user_passes_test(is_admin)
def admin_service_list_view(request):
    """
    Admin view to list all services (including inactive).
    """
    services = Service.objects.all()
    return render(request, 'services/admin_service_list.html', {'services': services})


@login_required
@user_passes_test(is_admin)
def admin_service_add_view(request):
    """
    Admin view to add a new service.
    """
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            service = form.save()
            messages.success(request, f'Service "{service.name}" has been added successfully!')
            return redirect('services:admin_service_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ServiceForm()
    
    return render(request, 'services/admin_service_form.html', {
        'form': form,
        'title': 'Add New Service',
        'button_text': 'Add Service'
    })


@login_required
@user_passes_test(is_admin)
def admin_service_edit_view(request, pk):
    """
    Admin view to edit an existing service.
    """
    service = get_object_or_404(Service, pk=pk)
    
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, f'Service "{service.name}" has been updated successfully!')
            return redirect('services:admin_service_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ServiceForm(instance=service)
    
    return render(request, 'services/admin_service_form.html', {
        'form': form,
        'service': service,
        'title': f'Edit {service.name}',
        'button_text': 'Update Service'
    })


@login_required
def staff_by_service_api(request):
    """
    AJAX endpoint: returns staff members appropriate for a given service.
    Maps service category to staff role:
      GROOMING → GROOMER
      VETERINARY → VETERINARIAN
    Also includes staff explicitly linked to the service via M2M.
    """
    service_id = request.GET.get('service_id')
    if not service_id:
        return JsonResponse({'error': 'Missing service_id'}, status=400)

    try:
        service = Service.objects.get(pk=service_id, is_active=True)
    except Service.DoesNotExist:
        return JsonResponse({'error': 'Service not found'}, status=404)

    # Map service category to staff role
    role_map = {
        'GROOMING': 'GROOMER',
        'VETERINARY': 'VETERINARIAN',
    }
    target_role = role_map.get(service.category)

    # Get staff linked to this service OR matching the role
    staff_qs = Staff.objects.filter(is_active=True)
    if target_role:
        staff_qs = staff_qs.filter(
            models.Q(services=service) | models.Q(role=target_role)
        ).distinct()

    staff_list = [
        {'id': s.id, 'name': s.get_full_name(), 'role': s.get_display_role()}
        for s in staff_qs
    ]
    return JsonResponse({'staff': staff_list})


@login_required
@user_passes_test(is_admin)
def admin_service_delete_view(request, pk):
    """
    Admin view to delete a service.
    """
    service = get_object_or_404(Service, pk=pk)
    
    if request.method == 'POST':
        service_name = service.name
        service.delete()
        messages.success(request, f'Service "{service_name}" has been deleted successfully!')
        return redirect('services:admin_service_list')
    
    return render(request, 'services/admin_service_confirm_delete.html', {'service': service})


@login_required
@user_passes_test(is_admin)
def admin_service_toggle_view(request, pk):
    """
    Admin view to toggle service active status.
    """
    service = get_object_or_404(Service, pk=pk)
    service.is_active = not service.is_active
    service.save()
    
    status = 'activated' if service.is_active else 'deactivated'
    messages.success(request, f'Service "{service.name}" has been {status}!')
    return redirect('services:admin_service_list')
