import os
import django
import requests
from io import BytesIO
from django.core.files.uploadedfile import InMemoryUploadedFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from courses.models import Course

# Course-related image URLs from placeholder services
# Using picsum.photos for random images with specific seeds for consistency
course_images = {
    'complete-python-bootcamp': 'https://picsum.photos/seed/python/800/600',
    'react-complete-guide': 'https://picsum.photos/seed/react/800/600',
    'data-science-python': 'https://picsum.photos/seed/datascience/800/600',
    'nodejs-backend-development': 'https://picsum.photos/seed/nodejs/800/600',
    'flutter-mobile-development': 'https://picsum.photos/seed/flutter/800/600',
    'sql-database-design': 'https://picsum.photos/seed/database/800/600',
    'docker-kubernetes': 'https://picsum.photos/seed/docker/800/600',
    'javascript-es6-masterclass': 'https://picsum.photos/seed/javascript/800/600',
}

print("Adding images to courses...")

for course_slug, image_url in course_images.items():
    try:
        course = Course.objects.get(slug=course_slug)
        
        # Download image
        response = requests.get(image_url, timeout=10)
        if response.status_code == 200:
            # Save image to course
            image_name = f"{course_slug}.jpg"
            
            # Create InMemoryUploadedFile
            image_file = InMemoryUploadedFile(
                BytesIO(response.content),
                None,
                image_name,
                'image/jpeg',
                len(response.content),
                None
            )
            
            course.thumbnail.save(image_name, image_file, save=True)
            print(f"✓ Added image to: {course.title}")
        else:
            print(f"✗ Failed to download image for: {course.title}")
            
    except Course.DoesNotExist:
        print(f"✗ Course not found: {course_slug}")
    except Exception as e:
        print(f"✗ Error adding image to {course_slug}: {str(e)}")

print("\n✅ Course images added successfully!")
