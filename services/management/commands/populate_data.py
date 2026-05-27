"""
Management command to populate sample services and staff data.

Usage:
    python manage.py populate_data
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date
from services.models import Service
from services.staff_models import Staff


class Command(BaseCommand):
    help = 'Populates the database with sample services and staff members'

    def handle(self, *args, **options):
        self.stdout.write('Populating database with sample data...\n')
        
        # Create Services
        self.create_services()
        
        # Create Staff
        self.create_staff()
        
        self.stdout.write(self.style.SUCCESS('\n✓ Database populated successfully!'))

    def create_services(self):
        """Create sample grooming and veterinary services."""
        
        grooming_services = [
            {
                'name': 'Basic Bath & Brush',
                'category': 'GROOMING',
                'description': 'A refreshing bath with premium shampoo, thorough brushing to remove loose fur, ear cleaning, and nail trimming. Perfect for maintaining your pet\'s hygiene between full grooming sessions.',
                'price': 35.00,
                'duration': 45,
            },
            {
                'name': 'Full Grooming Package',
                'category': 'GROOMING',
                'description': 'Complete grooming service including bath, haircut/styling, nail trimming, ear cleaning, teeth brushing, and finishing cologne spray. Your pet will look and smell amazing!',
                'price': 65.00,
                'duration': 90,
            },
            {
                'name': 'Breed-Specific Styling',
                'category': 'GROOMING',
                'description': 'Expert breed-specific cuts and styling for show dogs or breed standards. Includes full bath, conditioning treatment, precision cut, and finishing touches.',
                'price': 85.00,
                'duration': 120,
            },
            {
                'name': 'De-shedding Treatment',
                'category': 'GROOMING',
                'description': 'Specialized treatment to reduce shedding by up to 80%. Includes bath with de-shedding shampoo, conditioning, and thorough brushing with professional de-shedding tools.',
                'price': 55.00,
                'duration': 60,
            },
            {
                'name': 'Nail Trimming',
                'category': 'GROOMING',
                'description': 'Quick and careful nail trimming service. Our experienced groomers ensure a stress-free experience for your pet.',
                'price': 15.00,
                'duration': 15,
            },
            {
                'name': 'Teeth Cleaning',
                'category': 'GROOMING',
                'description': 'Non-anesthetic teeth cleaning to remove plaque and freshen breath. Includes inspection for dental issues.',
                'price': 25.00,
                'duration': 20,
            },
            {
                'name': 'Flea & Tick Treatment',
                'category': 'GROOMING',
                'description': 'Medicated bath treatment to eliminate fleas and ticks. Includes thorough inspection and preventive application.',
                'price': 45.00,
                'duration': 45,
            },
            {
                'name': 'Puppy\'s First Groom',
                'category': 'GROOMING',
                'description': 'Gentle introduction to grooming for puppies (8-16 weeks). Includes mini bath, light brushing, nail trim, and lots of positive reinforcement.',
                'price': 30.00,
                'duration': 30,
            },
        ]
        
        veterinary_services = [
            {
                'name': 'General Health Checkup',
                'category': 'VETERINARY',
                'description': 'Comprehensive wellness examination including weight check, heart and lung assessment, dental inspection, skin/coat evaluation, and discussion of any health concerns.',
                'price': 50.00,
                'duration': 30,
            },
            {
                'name': 'Vaccination Package',
                'category': 'VETERINARY',
                'description': 'Core vaccinations to protect your pet from common diseases. Includes DHPP for dogs or FVRCP for cats, plus rabies vaccination.',
                'price': 75.00,
                'duration': 20,
            },
            {
                'name': 'Deworming Treatment',
                'category': 'VETERINARY',
                'description': 'Internal parasite treatment and prevention. Includes fecal examination and appropriate deworming medication.',
                'price': 35.00,
                'duration': 15,
            },
            {
                'name': 'Microchip Implantation',
                'category': 'VETERINARY',
                'description': 'Permanent pet identification microchip implantation with registration. Quick, safe procedure for lifetime peace of mind.',
                'price': 45.00,
                'duration': 15,
            },
            {
                'name': 'Dental Cleaning (Anesthetic)',
                'category': 'VETERINARY',
                'description': 'Professional dental scaling and polishing under anesthesia. Includes pre-anesthetic bloodwork and full oral examination.',
                'price': 250.00,
                'duration': 120,
            },
            {
                'name': 'Spay/Neuter Consultation',
                'category': 'VETERINARY',
                'description': 'Pre-surgical consultation for spay/neuter procedure. Includes health assessment and discussion of the procedure, recovery, and aftercare.',
                'price': 40.00,
                'duration': 30,
            },
            {
                'name': 'Skin Allergy Treatment',
                'category': 'VETERINARY',
                'description': 'Diagnosis and treatment of skin allergies and dermatological conditions. Includes skin scraping, allergy testing if needed, and treatment plan.',
                'price': 85.00,
                'duration': 45,
            },
            {
                'name': 'Senior Pet Wellness Exam',
                'category': 'VETERINARY',
                'description': 'Comprehensive examination for pets 7+ years. Includes bloodwork, urinalysis, blood pressure check, and age-appropriate health screening.',
                'price': 120.00,
                'duration': 45,
            },
            {
                'name': 'Emergency Consultation',
                'category': 'VETERINARY',
                'description': 'Urgent care consultation for sudden illness or injury. Quick assessment and immediate treatment recommendations.',
                'price': 95.00,
                'duration': 30,
            },
        ]
        
        all_services = grooming_services + veterinary_services
        created_count = 0
        
        for service_data in all_services:
            service, created = Service.objects.get_or_create(
                name=service_data['name'],
                defaults=service_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'  Created service: {service.name}')
            else:
                self.stdout.write(f'  Service exists: {service.name}')
        
        self.stdout.write(self.style.SUCCESS(f'\n✓ Services: {created_count} created, {len(all_services) - created_count} already existed'))

    def create_staff(self):
        """Create sample staff members."""
        
        # Get services for assignment
        grooming_services = list(Service.objects.filter(category='GROOMING'))
        vet_services = list(Service.objects.filter(category='VETERINARY'))
        
        staff_members = [
            # Veterinarians
            {
                'first_name': 'Ananya',
                'last_name': 'Sharma',
                'role': 'VETERINARIAN',
                'specialization': 'GENERAL',
                'qualification': 'Doctor of Veterinary Medicine (DVM)',
                'experience_years': 12,
                'license_number': 'VET-2014-0892',
                'email': 'dr.sharma@furgroomed.com',
                'phone': '(555) 123-4567',
                'bio': 'Dr. Ananya Sharma has been caring for pets for over 12 years. She graduated from Cornell University College of Veterinary Medicine and has a passion for preventive care and pet wellness. Dr. Sharma is known for her gentle approach and excellent communication with pet parents.',
                'joined_date': date(2020, 3, 15),
                'services': vet_services,
            },
            {
                'first_name': 'Rajesh',
                'last_name': 'Iyer',
                'role': 'VETERINARIAN',
                'specialization': 'SURGERY',
                'qualification': 'DVM, DACVS (Diplomate, American College of Veterinary Surgeons)',
                'experience_years': 15,
                'license_number': 'VET-2011-0456',
                'email': 'dr.iyer@furgroomed.com',
                'phone': '(555) 123-4568',
                'bio': 'Dr. Rajesh Iyer is a board-certified veterinary surgeon with expertise in soft tissue and orthopedic procedures. He completed his surgical residency at UC Davis and has performed over 3,000 successful surgeries. He believes in minimally invasive techniques whenever possible.',
                'joined_date': date(2019, 6, 1),
                'services': vet_services,
            },
            {
                'first_name': 'Priya',
                'last_name': 'Mukherjee',
                'role': 'VETERINARIAN',
                'specialization': 'DENTAL',
                'qualification': 'DVM, AVDC (American Veterinary Dental College)',
                'experience_years': 8,
                'license_number': 'VET-2018-1234',
                'email': 'dr.mukherjee@furgroomed.com',
                'phone': '(555) 123-4569',
                'bio': 'Dr. Priya Mukherjee specializes in veterinary dentistry and oral surgery. She is passionate about dental health education and believes that good oral care is essential for overall pet wellness. She offers comprehensive dental services from routine cleanings to complex extractions.',
                'joined_date': date(2021, 1, 10),
                'services': vet_services,
            },
            {
                'first_name': 'Vikram',
                'last_name': 'Deshmukh',
                'role': 'VETERINARIAN',
                'specialization': 'EXOTIC',
                'qualification': 'DVM, Exotic Animal Medicine Certification',
                'experience_years': 10,
                'license_number': 'VET-2016-0789',
                'email': 'dr.deshmukh@furgroomed.com',
                'phone': '(555) 123-4570',
                'bio': 'Dr. Vikram Deshmukh has a special interest in exotic pets including birds, reptiles, and small mammals. He completed additional training in exotic animal medicine and regularly attends conferences to stay current with the latest treatment protocols for non-traditional pets.',
                'joined_date': date(2020, 9, 1),
                'services': vet_services,
            },
            # Groomers
            {
                'first_name': 'Kavitha',
                'last_name': 'Nair',
                'role': 'GROOMER',
                'specialization': 'GROOMING_ADVANCED',
                'qualification': 'Certified Master Groomer (CMG), International Professional Groomers',
                'experience_years': 10,
                'license_number': 'IPG-CMG-2016',
                'email': 'kavitha@furgroomed.com',
                'phone': '(555) 234-5678',
                'bio': 'Kavitha is a Certified Master Groomer with a decade of experience in creative styling and breed-specific cuts. She has won multiple grooming competitions and is known for her artistic flair. Kavitha treats every pet like her own and ensures a stress-free grooming experience.',
                'joined_date': date(2019, 4, 20),
                'services': grooming_services,
            },
            {
                'first_name': 'Arjun',
                'last_name': 'Reddy',
                'role': 'GROOMER',
                'specialization': 'GROOMING_BREED',
                'qualification': 'National Dog Groomers Association Certified',
                'experience_years': 7,
                'license_number': 'NDGA-2019-445',
                'email': 'arjun@furgroomed.com',
                'phone': '(555) 234-5679',
                'bio': 'Arjun specializes in breed-specific grooming for show dogs and maintains the highest standards of breed cuts. He has worked with champion dogs and understands the precise requirements for each breed. Arjun is patient, detail-oriented, and passionate about bringing out the best in every dog.',
                'joined_date': date(2020, 2, 1),
                'services': grooming_services,
            },
            {
                'first_name': 'Meera',
                'last_name': 'Patel',
                'role': 'GROOMER',
                'specialization': 'GROOMING_BASIC',
                'qualification': 'Professional Pet Groomer Certificate, Pet Industry Joint Advisory Council',
                'experience_years': 5,
                'license_number': 'PIJAC-2021-892',
                'email': 'meera@furgroomed.com',
                'phone': '(555) 234-5680',
                'bio': 'Meera brings warmth and gentleness to every grooming session. She specializes in working with anxious pets and puppies, using positive reinforcement techniques to create a calm environment. Meera is also trained in cat grooming and handles feline clients with expert care.',
                'joined_date': date(2021, 8, 15),
                'services': grooming_services,
            },
            {
                'first_name': 'Rohit',
                'last_name': 'Singhania',
                'role': 'GROOMER',
                'specialization': 'GROOMING_ADVANCED',
                'qualification': 'Certified Professional Groomer, International Society of Canine Cosmetologists',
                'experience_years': 8,
                'license_number': 'ISCC-2018-234',
                'email': 'rohit@furgroomed.com',
                'phone': '(555) 234-5681',
                'bio': 'Rohit is an expert in de-shedding treatments and coat conditioning. He has extensive knowledge of different coat types and the products best suited for each. Rohit is known for his efficiency without compromising quality, making him popular with busy pet parents.',
                'joined_date': date(2020, 5, 10),
                'services': grooming_services,
            },
            # Veterinary Assistants
            {
                'first_name': 'Lisa',
                'last_name': 'Anderson',
                'role': 'ASSISTANT',
                'specialization': 'GENERAL',
                'qualification': 'Certified Veterinary Technician (CVT)',
                'experience_years': 6,
                'license_number': 'CVT-2020-567',
                'email': 'lisa@furgroomed.com',
                'phone': '(555) 345-6789',
                'bio': 'Lisa is a certified veterinary technician who assists our doctors with examinations, procedures, and patient care. She has a special talent for keeping nervous pets calm and is skilled in blood draws, X-rays, and post-operative care.',
                'joined_date': date(2021, 3, 1),
                'services': vet_services[:5],  # Assign some vet services
            },
            {
                'first_name': 'Kevin',
                'last_name': 'Brown',
                'role': 'ASSISTANT',
                'specialization': 'SURGERY',
                'qualification': 'Registered Veterinary Technician (RVT), Surgical Specialty',
                'experience_years': 4,
                'license_number': 'RVT-2022-123',
                'email': 'kevin@furgroomed.com',
                'phone': '(555) 345-6790',
                'bio': 'Kevin specializes in surgical assistance and anesthesia monitoring. He works closely with Dr. Chen in the operating room and ensures the highest level of patient safety during procedures. Kevin is also responsible for preparing surgical suites and equipment sterilization.',
                'joined_date': date(2022, 1, 15),
                'services': vet_services[:5],
            },
            # Receptionist
            {
                'first_name': 'Michelle',
                'last_name': 'Davis',
                'role': 'RECEPTIONIST',
                'specialization': 'GENERAL',
                'qualification': 'Veterinary Office Management Certificate',
                'experience_years': 3,
                'license_number': '',
                'email': 'michelle@furgroomed.com',
                'phone': '(555) 456-7890',
                'bio': 'Michelle is the friendly face that greets you at Fur GroomMed. She manages appointments, handles inquiries, and ensures smooth daily operations. Michelle is knowledgeable about all our services and can help you find the right care for your pet.',
                'joined_date': date(2022, 6, 1),
                'services': [],
            },
        ]
        
        created_count = 0
        
        for staff_data in staff_members:
            services_to_assign = staff_data.pop('services', [])
            
            staff, created = Staff.objects.get_or_create(
                first_name=staff_data['first_name'],
                last_name=staff_data['last_name'],
                defaults=staff_data
            )
            
            if created:
                staff.services.set(services_to_assign)
                created_count += 1
                self.stdout.write(f'  Created staff: {staff.get_full_name()} ({staff.get_role_display()})')
            else:
                self.stdout.write(f'  Staff exists: {staff.get_full_name()}')
        
        self.stdout.write(self.style.SUCCESS(f'\n✓ Staff: {created_count} created, {len(staff_members) - created_count} already existed'))
