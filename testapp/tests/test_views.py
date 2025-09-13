from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)  # Authenticate the user

    def test_calculator_api_view_addition_positive_floats(self):
        """TC001: Successfully add two positive floats"""
        url = reverse('calculation-list')
        data = {'num1': 2.5, 'num2': 3.7, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 6.2)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculator_api_view_addition_positive_and_negative_floats(self):
        """TC002: Successfully add a positive and a negative float"""
        url = reverse('calculation-list')
        data = {'num1': 5.0, 'num2': -2.5, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 2.5)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculator_api_view_addition_invalid_input_type(self):
        """TC003: Reject addition with invalid input type"""
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 3.5, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data) #Expect 'num1' to have an error
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculator_api_view_addition_reject_max_input_value(self):
        """TC004: Reject addition when exceeding max input value"""
        url = reverse('calculation-list')
        data = {'num1': float('inf'), 'num2': 1.0, 'operator': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculator_api_view_subtraction_valid(self):
        """Requirement 2: TC001 Perform valid subtraction"""
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'num2': 5.2, 'operator': '-'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.3)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculator_api_view_subtraction_negative_from_positive(self):
        """Requirement 2: TC002 Subtract negative from positive number"""
        url = reverse('calculation-list')
        data = {'num1': 10.0, 'num2': -5.0, 'operator': '-'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 15.0)
        self.assertEqual(Calculation.objects.count(), 1)

        response_2 = self.client.get(url, data, format='json')  # make same request
        self.assertEqual(Calculation.objects.count(), 1)    # should still be 1 object in the database, not create new instances

    def test_calculator_api_view_subtraction_invalid_operand1(self):
        """Requirement 2: TC003 Reject invalid operand1 data type"""
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5.0, 'operator': '-'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculator_api_view_subtraction_missing_operand2(self):
        """Requirement 2: TC004 Reject missing operand2"""
        url = reverse('calculation-list')
        data = {'num1': 10.0, 'operator': '-'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculator_api_view_multiplication_positive_floats(self):
        """Requirement 3: TC001 Multiply two positive floats"""
        url = reverse('calculation-list')
        data = {'num1': 2.5, 'num2': 4.0, 'operator': '*'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculator_api_view_multiplication_positive_and_negative_float(self):
        """Requirement 3: TC002 Multiply a positive and a negative float"""
        url = reverse('calculation-list')
        data = {'num1': 3.0, 'num2': -2.0, 'operator': '*'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -6.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculator_api_view_multiplication_invalid_float(self):
        """Requirement 3: TC003 Reject multiplication with invalid float"""
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5.0, 'operator': '*'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)


    def test_calculator_api_view_division_positive_floats(self):
        """Requirement 4: TC001 Divide two positive floats"""
        url = reverse('calculation-list')
        data = {'num1': 10.0, 'num2': 2.0, 'operator': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculator_api_view_division_negative_floats(self):
        """Requirement 4: TC002 Divide two negative floats"""
        url = reverse('calculation-list')
        data = {'num1': -10.0, 'num2': -2.0, 'operator': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculator_api_view_division_by_zero(self):
        """Requirement 4: TC003 Attempt to divide by zero"""
        url = reverse('calculation-list')
        data = {'num1': 10.0, 'num2': 0.0, 'operator': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculator_api_view_division_invalid_input_data_type(self):
        """Requirement 4: TC004 Invalid input data type"""
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 2.0, 'operator': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)