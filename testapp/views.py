from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API view for performing calculations.
    """

    def post(self, request):
        """
        Performs the calculation based on the provided data.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operator = serializer.validated_data['operator']

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                result = num1 / num2
            else:
                return Response({"error": "Invalid operator"}, status=status.HTTP_400_BAD_REQUEST)

            serializer.validated_data['result'] = result
            serializer.save(result=result)

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Returns the list of all calculations.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    """
    API view for retrieving, updating or deleting a Calculation instance.
    """
    def get_object(self, pk):
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            raise status.HTTP_404_NOT_FOUND

    def get(self, request, pk):
        calculation = self.get_object(pk)
        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def put(self, request, pk):
        calculation = self.get_object(pk)
        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        calculation = self.get_object(pk)
        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)