from django.urls import path

#from .views import DrinkListCreate, DrinkReviewListCreate
from . import views

urlpatterns = [
    path("drink/", views.DrinkListCreate.as_view()),
    path("drink/<int:pk>/", views.DrinkRetrieve.as_view()),
    path("drinkreview/<int:pk>/", views.DrinkReviewCreate.as_view()),
    path("drinkreviewlist/", views.DrinkReviewList.as_view()),
]