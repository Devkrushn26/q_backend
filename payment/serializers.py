from rest_framework import serializers
from .models import Payment
from courses.serializers import CourseSerializer

class PaymentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    
    class Meta:
        model = Payment
        fields = '__all__' 
