from rest_framework import serializers
from .models import CartItem
from courses.serializers import CourseSerializer
from user.serializers import UserProfileSerializer

class CartItemSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    user= UserProfileSerializer(source='user.profile', read_only=True)
    class Meta:
        model = CartItem
        fields = '__all__'
        
class CartItemAddSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'