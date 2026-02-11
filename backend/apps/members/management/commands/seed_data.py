"""
Management command to seed demo data for Oxygen Fitness Studio.
"""
from datetime import date, timedelta, time
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed the database with demo data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding demo data...')

        # Create admin user
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@oxygenfitness.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': 'admin',
                'is_staff': True,
                'is_superuser': True,
                'phone': '9876543210',
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('Admin user created (admin/admin123)'))

        # Create membership plans
        from apps.plans.models import MembershipPlan

        plans_data = [
            {
                'name': 'Daily Pass',
                'slug': 'daily-pass',
                'description': 'Access gym for one day',
                'duration_type': 'daily',
                'duration_days': 1,
                'price': Decimal('200'),
                'features': ['Gym access', 'Locker'],
                'sort_order': 1,
            },
            {
                'name': 'Monthly Basic',
                'slug': 'monthly-basic',
                'description': 'Basic monthly gym membership',
                'duration_type': 'monthly',
                'duration_days': 30,
                'price': Decimal('1500'),
                'discount_price': Decimal('1299'),
                'features': ['Gym access', 'Locker', 'Cardio area', 'Weight training'],
                'sort_order': 2,
            },
            {
                'name': 'Monthly Premium',
                'slug': 'monthly-premium',
                'description': 'Premium monthly membership with personal trainer',
                'duration_type': 'monthly',
                'duration_days': 30,
                'price': Decimal('3000'),
                'discount_price': Decimal('2499'),
                'features': [
                    'Gym access', 'Personal trainer', 'Diet plan',
                    'Locker', 'Steam/Sauna', 'Group classes',
                ],
                'includes_trainer': True,
                'is_featured': True,
                'sort_order': 3,
            },
            {
                'name': 'Quarterly Standard',
                'slug': 'quarterly-standard',
                'description': '3-month gym membership',
                'duration_type': 'quarterly',
                'duration_days': 90,
                'price': Decimal('4000'),
                'discount_price': Decimal('3499'),
                'features': ['Gym access', 'Locker', 'Cardio area', 'Weight training', 'Group classes'],
                'sort_order': 4,
            },
            {
                'name': 'Half Yearly',
                'slug': 'half-yearly',
                'description': '6-month gym membership',
                'duration_type': 'half_yearly',
                'duration_days': 180,
                'price': Decimal('7000'),
                'discount_price': Decimal('5999'),
                'features': [
                    'Gym access', 'Personal trainer (2x/week)', 'Diet plan',
                    'Locker', 'Steam/Sauna', 'Group classes', 'Freeze option (7 days)',
                ],
                'includes_trainer': True,
                'max_freeze_days': 7,
                'sort_order': 5,
            },
            {
                'name': 'Annual Elite',
                'slug': 'annual-elite',
                'description': 'Annual elite membership - best value!',
                'duration_type': 'yearly',
                'duration_days': 365,
                'price': Decimal('12000'),
                'discount_price': Decimal('9999'),
                'features': [
                    'Unlimited gym access', 'Personal trainer', 'Custom diet plan',
                    'Premium locker', 'Steam/Sauna', 'All group classes',
                    'Guest pass (2/month)', 'Freeze option (15 days)',
                    'Priority booking', 'Supplements discount',
                ],
                'includes_trainer': True,
                'is_featured': True,
                'max_freeze_days': 15,
                'sort_order': 6,
            },
        ]

        for plan_data in plans_data:
            MembershipPlan.objects.get_or_create(
                slug=plan_data['slug'],
                defaults=plan_data,
            )
        self.stdout.write(self.style.SUCCESS(f'Created {len(plans_data)} membership plans'))

        # Create time slots
        from apps.bookings.models import TimeSlot

        slots_data = [
            {'name': 'Early Morning', 'start_time': time(5, 0), 'end_time': time(6, 0), 'max_capacity': 25},
            {'name': 'Morning', 'start_time': time(6, 0), 'end_time': time(7, 0), 'max_capacity': 30},
            {'name': 'Morning Rush', 'start_time': time(7, 0), 'end_time': time(8, 0), 'max_capacity': 35},
            {'name': 'Mid Morning', 'start_time': time(8, 0), 'end_time': time(9, 0), 'max_capacity': 30},
            {'name': 'Late Morning', 'start_time': time(9, 0), 'end_time': time(10, 0), 'max_capacity': 25},
            {'name': 'Pre Lunch', 'start_time': time(10, 0), 'end_time': time(11, 0), 'max_capacity': 20},
            {'name': 'Lunch Break', 'start_time': time(12, 0), 'end_time': time(13, 0), 'max_capacity': 15},
            {'name': 'Afternoon', 'start_time': time(14, 0), 'end_time': time(15, 0), 'max_capacity': 15},
            {'name': 'Late Afternoon', 'start_time': time(15, 0), 'end_time': time(16, 0), 'max_capacity': 20},
            {'name': 'Pre Evening', 'start_time': time(16, 0), 'end_time': time(17, 0), 'max_capacity': 25},
            {'name': 'Evening Rush', 'start_time': time(17, 0), 'end_time': time(18, 0), 'max_capacity': 35},
            {'name': 'Peak Evening', 'start_time': time(18, 0), 'end_time': time(19, 0), 'max_capacity': 40},
            {'name': 'Evening', 'start_time': time(19, 0), 'end_time': time(20, 0), 'max_capacity': 35},
            {'name': 'Late Evening', 'start_time': time(20, 0), 'end_time': time(21, 0), 'max_capacity': 25},
            {'name': 'Night', 'start_time': time(21, 0), 'end_time': time(22, 0), 'max_capacity': 15},
        ]

        for slot_data in slots_data:
            TimeSlot.objects.get_or_create(
                name=slot_data['name'],
                defaults=slot_data,
            )
        self.stdout.write(self.style.SUCCESS(f'Created {len(slots_data)} time slots'))

        # Create trainers
        trainers_data = [
            {
                'username': 'trainer_arjun',
                'first_name': 'Arjun',
                'last_name': 'Kumar',
                'email': 'arjun@oxygenfitness.com',
                'specialization': 'Weight Training & Bodybuilding',
                'experience_years': 8,
                'bio': 'Certified personal trainer with 8+ years of experience in bodybuilding and strength training.',
                'certification': 'ACE Certified, ISSA Sports Nutrition',
                'hourly_rate': Decimal('500'),
                'rating': Decimal('4.8'),
            },
            {
                'username': 'trainer_priya',
                'first_name': 'Priya',
                'last_name': 'Sharma',
                'email': 'priya@oxygenfitness.com',
                'specialization': 'Yoga & Functional Training',
                'experience_years': 6,
                'bio': 'Expert in yoga, functional training, and flexibility improvement.',
                'certification': 'RYT-500, NASM-CPT',
                'hourly_rate': Decimal('600'),
                'rating': Decimal('4.9'),
            },
            {
                'username': 'trainer_raj',
                'first_name': 'Raj',
                'last_name': 'Patel',
                'email': 'raj@oxygenfitness.com',
                'specialization': 'CrossFit & HIIT',
                'experience_years': 5,
                'bio': 'CrossFit Level 2 trainer specializing in high-intensity workouts.',
                'certification': 'CrossFit L2, NSCA-CSCS',
                'hourly_rate': Decimal('550'),
                'rating': Decimal('4.7'),
            },
        ]

        from apps.trainers.models import Trainer

        for t_data in trainers_data:
            user_data = {
                'username': t_data.pop('username'),
                'first_name': t_data.pop('first_name'),
                'last_name': t_data.pop('last_name'),
                'email': t_data.pop('email'),
                'role': 'trainer',
                'phone': '9876500000',
            }
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults=user_data,
            )
            if created:
                user.set_password('trainer123')
                user.save()

            Trainer.objects.get_or_create(
                user=user,
                defaults=t_data,
            )
        self.stdout.write(self.style.SUCCESS(f'Created {len(trainers_data)} trainers'))

        # Create gallery categories
        from apps.gallery.models import GalleryCategory

        categories = [
            {'name': 'Gym Floor', 'slug': 'gym-floor', 'sort_order': 1},
            {'name': 'Equipment', 'slug': 'equipment', 'sort_order': 2},
            {'name': 'Group Classes', 'slug': 'group-classes', 'sort_order': 3},
            {'name': 'Events', 'slug': 'events', 'sort_order': 4},
            {'name': 'Transformations', 'slug': 'transformations', 'sort_order': 5},
        ]

        for cat_data in categories:
            GalleryCategory.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data,
            )
        self.stdout.write(self.style.SUCCESS(f'Created {len(categories)} gallery categories'))

        self.stdout.write(self.style.SUCCESS('✅ Demo data seeded successfully!'))
        self.stdout.write(self.style.WARNING('Admin credentials: admin / admin123'))
