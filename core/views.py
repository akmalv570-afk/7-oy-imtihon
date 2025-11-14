from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .serializers import CarSerializer
from .models import Car
from rest_framework.filters import SearchFilter,OrderingFilter


class CarViewSet(ModelViewSet):
    serializer_class = CarSerializer
    queryset = Car.objects.all()
    filter_backends = [SearchFilter,OrderingFilter]
    search_fields = ['name','brand']
    ordering_fields = ['price',"year"]

    
    def get_queryset(self):
        quetyset = super().get_queryset()
        milleage_lte = self.request.query_params.get("milleage_lte")
        milleage_gte = self.request.query_params.get("milleage_gte")
        if milleage_lte:
            quetyset = quetyset.filter(milleage__lte=milleage_lte)

        if milleage_gte:
            quetyset = quetyset.filter(milleage__gte=milleage_gte)
        
        return quetyset
        


