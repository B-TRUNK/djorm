from django.db import models
from django.contrib.auth.models import User

"""
1 - User
2 - Restaurant
3 - Rating
"""

class Restaurant(models.Model):
    class TypeChoices(models.TextChoices):
        INDIAN      = "IND", "Indian"
        CHINESE     = "CHI", "Chinese"
        ITALIAN     = "ITA", "Italian"
        FRENCH      = "FRA", "French"
        EGYPTIAN    = "EGY", "Egyptian"
        MEXICAN     = "MIX", "Mixican"
        GREEK       = "GRE", "Greek"
        OTHER       = "OTH", "Other"

    name = models.CharField(max_length=100)
    website = models.URLField(default='' , max_length=200)
    date_opened = models.DateTimeField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    restaurant_type = models.CharField(max_length=3,blank='False', choices=TypeChoices.choices)

    def __str__(self):
        return self.name
    

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='ratings')
    rating = models.PositiveSmallIntegerField()


    def __str__(self):
        return f"Rating: {self.rating}"
    

class sale(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.SET_NULL, null=True, related_name='sales')
    income = models.DecimalField(max_digits=8, decimal_places=2)
    datetime = models.DateTimeField()