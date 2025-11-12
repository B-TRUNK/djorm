from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator,MaxValueValidator
from django.core.exceptions import ValidationError

"""
1 - User
2 - Restaurant
3 - Rating
"""

# Writing a custom Validator
def validate_restaurant_names_begin_with_a(value):
    if not value.startswith('a'):
        raise ValidationError("Restaurant Name Must Starts with letter A")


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

    name = models.CharField(max_length=100, validators=[validate_restaurant_names_begin_with_a])
    website = models.URLField(default='' , max_length=200)
    date_opened = models.DateTimeField()
    latitude = models.FloatField(validators=[MinValueValidator(-90) ,MaxValueValidator(90)])
    longitude = models.FloatField(validators=[MinValueValidator(-180) ,MaxValueValidator(180)])
    restaurant_type = models.CharField(max_length=3,blank='False', choices=TypeChoices.choices)

    def __str__(self):
        return self.name
    

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='ratings')
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1) ,MaxValueValidator(5)]
    )


    def __str__(self):
        return f"Rating: {self.rating}"
    

class sale(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.SET_NULL, null=True, related_name='sales')
    income = models.DecimalField(max_digits=8, decimal_places=2)
    datetime = models.DateTimeField()