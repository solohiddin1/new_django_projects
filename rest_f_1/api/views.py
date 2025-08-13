from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import CarSerializer
from app1.models import Cars

@api_view(['GET'])
def getData(request):
    ism = 'hello'
    cars = Cars.objects.all()
    serializer = CarSerializer(cars, many = True)
    return Response(serializer.data) 