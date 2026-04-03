import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from user.models import User
from courses.models import Course
from payment.models import Payment

print("=== Payment Verification ===\n")

# Get superuser
superuser = User.objects.filter(is_superuser=True).first()
if superuser:
    print(f"Superuser: {superuser.email}")
    
    # Get payments for superuser
    payments = Payment.objects.filter(user=superuser)
    print(f"\nPurchased Courses ({payments.count()}):")
    for payment in payments:
        print(f"  - {payment.course.title} (${payment.amount})")
        print(f"    Course ID: {payment.course.id}")
        print(f"    Payment Date: {payment.payment_date}")
        print(f"    Payment Intent: {payment.payment_intent}\n")
else:
    print("No superuser found!")

# Show all courses
all_courses = Course.objects.all()
print(f"\nAll Courses ({all_courses.count()}):")
for course in all_courses:
    is_purchased = Payment.objects.filter(user=superuser, course=course).exists() if superuser else False
    status = "✓ PURCHASED" if is_purchased else "✗ Not purchased"
    print(f"  {status} - ID:{course.id} - {course.title}")
