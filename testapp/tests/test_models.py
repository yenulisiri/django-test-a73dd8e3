from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operator='+',
            result=15.0
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 15.0)

    def test_calculation_str_method(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            num1=2.0,
            num2=3.0,
            operator='*',
            result=6.0
        )
        self.assertEqual(str(calculation), "2.0 * 3.0 = 6.0")