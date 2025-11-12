from django import forms
from ormapp.models import Rating, Restaurant
from django.core.validators import MinValueValidator, MaxValueValidator

# Approach 1
class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ('restaurant', 'user', 'rating')

class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        #after applying name validation on restaurant name AMD/OR Choices(restaurant_type)
        fields = ('name', 'restaurant_type')


# Approach 2
# class RatingForm(forms.Form):
#     rating = forms.IntegerField(validators=[MinValueValidator(1) ,MaxValueValidator(5)])
