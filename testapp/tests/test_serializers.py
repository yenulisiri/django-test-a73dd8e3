from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test the CalculationSerializer with valid data."""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operator': '+'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_calculation_serializer_invalid_data_divide_by_zero(self):
        """Test the CalculationSerializer with invalid data (divide by zero)."""
        data = {
            'num1': 10.0,
            'num2': 0.0,
            'operator': '/'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Cannot divide by zero.", serializer.errors['non_field_errors'])

    def test_calculation_serializer_read_only_fields(self):
        """Test that the 'result' field is read-only."""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operator': '+',
            'result': 20.0  # Attempt to set result
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertNotEqual(calculation.result, 20.0)