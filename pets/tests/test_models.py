"""
Tests for Pet model.
"""

import pytest
from django.core.exceptions import ValidationError
from pets.models import Pet


@pytest.mark.django_db
class TestPetModel:
    """Test cases for the Pet model."""
    
    def test_pet_creation(self, pet):
        """Test that a pet can be created successfully."""
        assert pet.id is not None
        assert pet.name == 'Buddy'
        assert pet.species == 'DOG'
    
    def test_pet_str_representation(self, pet):
        """Test the string representation of a pet."""
        expected = f"{pet.name} ({pet.get_species_display()}) - {pet.owner.username}"
        assert str(pet) == expected
    
    def test_pet_age_validation(self, user):
        """Test that pet age is validated within reasonable range (0-30)."""
        # Test valid age
        pet = Pet(
            owner=user,
            name='Max',
            species='DOG',
            breed='Labrador',
            age=5
        )
        pet.full_clean()  # Should not raise
        
        # Test maximum age boundary
        pet.age = 30
        pet.full_clean()  # Should not raise
        
        # Test age exceeding maximum
        pet.age = 31
        with pytest.raises(ValidationError):
            pet.full_clean()
    
    def test_pet_species_choices(self, user):
        """Test that only valid species are accepted."""
        valid_species = ['DOG', 'CAT', 'BIRD', 'RABBIT', 'HAMSTER', 'FISH', 'OTHER']
        
        for species in valid_species:
            pet = Pet(
                owner=user,
                name='TestPet',
                species=species,
                breed='Test Breed',
                age=2
            )
            pet.full_clean()  # Should not raise
    
    def test_pet_weight_optional(self, user):
        """Test that weight field is optional."""
        pet = Pet.objects.create(
            owner=user,
            name='Fluffy',
            species='CAT',
            breed='Persian',
            age=3
            # weight is not provided
        )
        assert pet.weight is None
    
    def test_pet_notes_optional(self, user):
        """Test that notes field is optional."""
        pet = Pet.objects.create(
            owner=user,
            name='Tweety',
            species='BIRD',
            breed='Canary',
            age=1
            # notes not provided
        )
        assert pet.notes == ''
