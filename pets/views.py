"""
Pets Views

Views for pet profile management:
- List all pets (for user)
- Add new pet
- Edit pet
- Delete pet
- View pet details
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import HttpResponseForbidden

from .models import Pet, MedicalRecord
from .forms import PetForm, MedicalRecordForm
from accounts.utils import is_admin


@login_required
def pet_list_view(request):
    """
    Display list of all pets owned by the current user.
    """
    pets = Pet.objects.filter(owner=request.user)
    return render(request, 'pets/pet_list.html', {'pets': pets})


@login_required
def pet_detail_view(request, pk):
    """
    Display details of a specific pet with medical history timeline.
    Owner and admin/staff can view.
    """
    pet = get_object_or_404(Pet, pk=pk)
    
    # Check if user is the owner or admin
    if pet.owner != request.user and not request.user.is_staff:
        return HttpResponseForbidden("You don't have permission to view this pet.")
    
    # Get medical history for this pet
    medical_records = pet.medical_records.select_related('booking', 'created_by').all()
    
    return render(request, 'pets/pet_detail.html', {
        'pet': pet,
        'medical_records': medical_records,
    })


@login_required
def pet_add_view(request):
    """
    Add a new pet for the current user.
    """
    if request.method == 'POST':
        form = PetForm(request.POST)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = request.user
            pet.save()
            messages.success(request, f'{pet.name} has been added successfully!')
            return redirect('pets:pet_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PetForm()
    
    return render(request, 'pets/pet_form.html', {
        'form': form,
        'title': 'Add New Pet',
        'button_text': 'Add Pet'
    })


@login_required
def pet_edit_view(request, pk):
    """
    Edit an existing pet.
    Only the owner can edit their pet.
    """
    pet = get_object_or_404(Pet, pk=pk)
    
    # Check if user is the owner
    if pet.owner != request.user:
        return HttpResponseForbidden("You don't have permission to edit this pet.")
    
    if request.method == 'POST':
        form = PetForm(request.POST, instance=pet)
        if form.is_valid():
            form.save()
            messages.success(request, f'{pet.name} has been updated successfully!')
            return redirect('pets:pet_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PetForm(instance=pet)
    
    return render(request, 'pets/pet_form.html', {
        'form': form,
        'pet': pet,
        'title': f'Edit {pet.name}',
        'button_text': 'Update Pet'
    })


@login_required
def pet_delete_view(request, pk):
    """
    Delete a pet.
    Only the owner can delete their pet.
    """
    pet = get_object_or_404(Pet, pk=pk)
    
    # Check if user is the owner
    if pet.owner != request.user:
        return HttpResponseForbidden("You don't have permission to delete this pet.")
    
    if request.method == 'POST':
        pet_name = pet.name
        pet.delete()
        messages.success(request, f'{pet_name} has been removed successfully!')
        return redirect('pets:pet_list')
    
    return render(request, 'pets/pet_confirm_delete.html', {'pet': pet})


@login_required
@user_passes_test(is_admin)
def add_medical_record_view(request, pk):
    """
    Admin/staff view to add a medical record for a pet.
    """
    pet = get_object_or_404(Pet, pk=pk)
    
    if request.method == 'POST':
        form = MedicalRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.pet = pet
            record.created_by = request.user
            record.save()
            messages.success(request, f'Medical record added for {pet.name}.')
            return redirect('pets:pet_detail', pk=pet.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = MedicalRecordForm()
    
    return render(request, 'pets/add_medical_record.html', {
        'form': form,
        'pet': pet,
    })
