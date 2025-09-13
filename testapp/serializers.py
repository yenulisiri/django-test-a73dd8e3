from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    """
    class Meta:
        model = Calculation
        fields = '__all__'
        read_only_fields = ['result']

    def validate(self, data):
        """
        Validate the input data.
        """
        if data['operator'] == '/' and data['num2'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")
        return data