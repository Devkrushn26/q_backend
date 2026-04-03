import os

# Set Cloudinary environment variables BEFORE Django setup
os.environ['CLOUDINARY_CLOUD_NAME'] = 'dgdumobsz'
os.environ['CLOUDINARY_API_KEY'] = '533525917358518'
os.environ['CLOUDINARY_API_SECRET'] = 'svMEwVKI3sV-gyflN5ExlxIxE4A'

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

import cloudinary
import cloudinary.uploader

print("Testing Cloudinary connection...")
print(f"Cloud Name: {cloudinary.config().cloud_name}")
print(f"API Key: {cloudinary.config().api_key}")

# Test upload with a simple test
try:
    # Create a simple test file
    test_content = b"Test image content"
    
    # Try to get account info (this will verify credentials)
    result = cloudinary.api.ping()
    print("\n✅ Cloudinary connection successful!")
    print(f"Status: {result.get('status', 'OK')}")
    
except Exception as e:
    print(f"\n❌ Cloudinary connection failed: {str(e)}")
