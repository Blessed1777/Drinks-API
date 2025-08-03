from django.shortcuts import render, get_object_or_404
from rest_framework import generics
from .models import Drink, DrinkReview
from .serializers import DrinkReviewSerializer, DrinkSerializer


class DrinkListCreate(generics.ListCreateAPIView):
    queryset = Drink.objects.all()
    serializer_class = DrinkSerializer

class DrinkRetrieve(generics.RetrieveAPIView):
    queryset = Drink.objects.all()
    serializer_class = DrinkSerializer

class DrinkReviewCreate(generics.CreateAPIView):
    serializer_class = DrinkReviewSerializer

    def perform_create(self, serializer):
        drink_id = self.kwargs['pk']
        drink = get_object_or_404(Drink, pk = drink_id)
        serializer.save(drink=drink)

class DrinkReviewList(generics.ListAPIView):
    queryset = DrinkReview.objects.all()
    serializer_class = DrinkReviewSerializer