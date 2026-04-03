"""
Test Payment Views - For development/testing without real Stripe keys
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status
from .models import Payment
from courses.models import Course
from decimal import Decimal
from datetime import datetime

class TestPaymentAPIView(APIView):
    """
    Test payment endpoint that simulates successful payment
    Use this for testing without real Stripe integration
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        try:
            user = request.user
            checked_courses = request.data.get('checkedCourses', [])
            total_price = request.data.get('totalPrice', 0)
            
            if not checked_courses:
                return Response(
                    {'error': 'No courses selected'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Create payment records for each course
            created_payments = []
            for course_id in checked_courses:
                try:
                    course = Course.objects.get(pk=course_id)
                    
                    # Check if already purchased
                    existing = Payment.objects.filter(user=user, course=course).first()
                    if existing:
                        continue
                    
                    # Create payment record
                    payment = Payment.objects.create(
                        user=user,
                        course=course,
                        amount=Decimal(str(course.price)),
                        payment_intent=f"test_payment_{user.id}_{course_id}_{datetime.now().timestamp()}"
                    )
                    created_payments.append({
                        'course_id': course.id,
                        'course_title': course.title,
                        'amount': float(course.price)
                    })
                    
                except Course.DoesNotExist:
                    continue
            
            return Response({
                'success': True,
                'message': f'Successfully purchased {len(created_payments)} course(s)',
                'payments': created_payments
            }, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
