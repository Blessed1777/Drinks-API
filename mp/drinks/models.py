from django.db import models

class Drink(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

class DrinkReview(models.Model):
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(default=1)
    comment = models.TextField()
