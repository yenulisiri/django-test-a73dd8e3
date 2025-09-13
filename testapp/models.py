from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Calculation(models.Model):
    """
    Represents a calculation performed by the calculator.
    Stores the operands, operator, and result.
    """
    num1 = models.FloatField(verbose_name="First Number")
    num2 = models.FloatField(verbose_name="Second Number")
    operator = models.CharField(
        max_length=1,
        choices=[
            ('+', 'Addition'),
            ('-', 'Subtraction'),
            ('*', 'Multiplication'),
            ('/', 'Division'),
        ],
        verbose_name="Operator"
    )
    result = models.FloatField(verbose_name="Result")
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Timestamp")

    def __str__(self):
        return f"{self.num1} {self.operator} {self.num2} = {self.result}"