from rest_framework import serializers
from .models import Drink, DrinkReview

class DrinkReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = DrinkReview
        fields = ["id", "drink", "rating", "comment"]
        read_only_fields = ["drink"]

class DrinkSerializer(serializers.ModelSerializer):
    review = DrinkReviewSerializer(many = True, read_only = True)
    is_reviewed =serializers.SerializerMethodField()
    class Meta:
        model = Drink
        fields = ["id", "name", "description","is_reviewed", "review"] 

        def get_review(self, obj):
            return obj.review.exists()