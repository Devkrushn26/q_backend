import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from user.models import User
from courses.models import Course
from payment.models import Payment
from decimal import Decimal

print("Creating dummy payments...")

# Get the superuser
superuser = User.objects.filter(is_superuser=True).first()
if not superuser:
    print("No superuser found!")
    exit()

# Get all users
users = list(User.objects.all())
print(f"Found {len(users)} users")

# Get all courses
courses = list(Course.objects.all())
print(f"Found {len(courses)} courses")

# Create dummy payments for the superuser (purchase first 3 courses)
courses_to_purchase = courses[:3]

for course in courses_to_purchase:
    # Check if payment already exists
    existing = Payment.objects.filter(user=superuser, course=course).first()
    if existing:
        print(f"✓ Payment already exists: {superuser.email} - {course.title}")
    else:
        payment = Payment.objects.create(
            user=superuser,
            course=course,
            amount=Decimal(str(course.price)),
            payment_intent=f"dummy_intent_{superuser.id}_{course.id}"
        )
        print(f"✓ Created payment: {superuser.email} - {course.title} (${course.price})")

print(f"\n✅ Total payments in database: {Payment.objects.count()}")
print(f"✅ Superuser ({superuser.email}) has purchased {Payment.objects.filter(user=superuser).count()} courses")
