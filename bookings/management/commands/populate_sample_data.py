"""
Management command to populate sample data for Fur GroomMed.
Run with: python manage.py populate_sample_data
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from services.models import Service
from pets.models import Pet
from bookings.models import Booking
from datetime import date, timedelta


class Command(BaseCommand):
    help = 'Populates the database with sample data for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample data...\n')
        
        # Create Services
        services_data = [
            # Grooming Services
            {
                'name': 'Full Body Grooming',
                'category': 'GROOMING',
                'description': 'Complete grooming package including bath, haircut, nail trimming, ear cleaning, and styling. Perfect for all breeds.',
                'price': 75.00,
                'duration': 90,
            },
            {
                'name': 'Bath & Brush',
                'category': 'GROOMING',
                'description': 'Refreshing bath with premium shampoo, thorough brushing, and blow dry. Keeps your pet clean and fresh.',
                'price': 35.00,
                'duration': 45,
            },
            {
                'name': 'Nail Trimming',
                'category': 'GROOMING',
                'description': 'Professional nail trimming service to keep your pet comfortable and prevent scratching.',
                'price': 15.00,
                'duration': 15,
            },
            {
                'name': 'Ear Cleaning',
                'category': 'GROOMING',
                'description': 'Gentle ear cleaning to remove wax and debris, preventing infections.',
                'price': 20.00,
                'duration': 20,
            },
            {
                'name': 'Teeth Brushing',
                'category': 'GROOMING',
                'description': 'Dental hygiene service using pet-safe toothpaste for fresh breath and healthy gums.',
                'price': 25.00,
                'duration': 20,
            },
            # Veterinary Services
            {
                'name': 'General Health Checkup',
                'category': 'VETERINARY',
                'description': 'Comprehensive health examination including weight check, heart rate, temperature, and overall wellness assessment.',
                'price': 50.00,
                'duration': 30,
            },
            {
                'name': 'Vaccination',
                'category': 'VETERINARY',
                'description': 'Essential vaccinations to protect your pet from common diseases. Includes consultation.',
                'price': 40.00,
                'duration': 20,
            },
            {
                'name': 'Dental Examination',
                'category': 'VETERINARY',
                'description': 'Professional dental checkup to identify and prevent oral health issues.',
                'price': 45.00,
                'duration': 30,
            },
            {
                'name': 'Microchipping',
                'category': 'VETERINARY',
                'description': 'Permanent identification microchip implantation for pet safety and recovery if lost.',
                'price': 55.00,
                'duration': 15,
            },
            {
                'name': 'Deworming',
                'category': 'VETERINARY',
                'description': 'Treatment to eliminate internal parasites and maintain digestive health.',
                'price': 30.00,
                'duration': 15,
            },
        ]

        for service_data in services_data:
            service, created = Service.objects.get_or_create(
                name=service_data['name'],
                defaults=service_data
            )
            if created:
                self.stdout.write(f'Created service: {service.name}')

        # Create test users (if they don't exist)
        test_users = [
            {
                'username': 'testuser',
                'email': 'testuser@example.com',
                'password': 'testpass123',
                'first_name': 'John',
                'last_name': 'Doe',
            },
            {
                'username': 'petlover',
                'email': 'petlover@example.com',
                'password': 'petpass123',
                'first_name': 'Jane',
                'last_name': 'Smith',
            },
        ]

        for user_data in test_users:
            if not User.objects.filter(username=user_data['username']).exists():
                user = User.objects.create_user(
                    username=user_data['username'],
                    email=user_data['email'],
                    password=user_data['password'],
                    first_name=user_data['first_name'],
                    last_name=user_data['last_name'],
                )
                self.stdout.write(f'Created user: {user.username}')

        # Create sample pets for testuser
        testuser = User.objects.get(username='testuser')
        pets_data = [
            {
                'owner': testuser,
                'name': 'Buddy',
                'species': 'DOG',
                'breed': 'Golden Retriever',
                'age': 3,
                'weight': 30.5,
                'notes': 'Friendly and loves treats',
            },
            {
                'owner': testuser,
                'name': 'Whiskers',
                'species': 'CAT',
                'breed': 'Persian',
                'age': 2,
                'weight': 4.2,
                'notes': 'Shy at first but very affectionate',
            },
        ]

        for pet_data in pets_data:
            pet, created = Pet.objects.get_or_create(
                owner=pet_data['owner'],
                name=pet_data['name'],
                defaults=pet_data
            )
            if created:
                self.stdout.write(f'Created pet: {pet.name}')

        self.stdout.write(self.style.SUCCESS('\nSample data created successfully!'))
        self.stdout.write('\nTest Credentials:')
        self.stdout.write('  User: testuser / testpass123')
        self.stdout.write('  User: petlover / petpass123')
        self.stdout.write('\nCreate admin with: python manage.py createsuperuser')
