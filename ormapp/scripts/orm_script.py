from ormapp.models import Restaurant, User, Rating, sale
from django.utils import timezone
from django.db import connection

def run():

    # 1 - Saving a new Raw into DataBase
    # restaurant = Restaurant()
    # restaurant.name = 'My Egyptian Restaurant'
    # restaurant.latitude = 50.2
    # restaurant.longitude = 49.7
    # restaurant.date_opened = timezone.now()
    # restaurant.restaurant_type = Restaurant.TypeChoices.EGYPTIAN

    # restaurant.save()

    # 2 - Retrieve Data From A DB Table
    # restaurants = Restaurant.objects.all()
    # restaurants = Restaurant.objects.all()[0]
    # restaurants = Restaurant.objects.first()
    # restaurants = Restaurant.objects.last()
    # restaurants = Restaurant.objects.count()

    # print(restaurants)
    # print(connection.queries)

    # python manage.py shell_plus --print-sql
    # Restaurant.objects.all()

    # Restaurant.objects.create(

    #     name = 'My French Restaurant',
    #     latitude = 50.2,
    #     longitude = 49.7,
    #     date_opened = timezone.now(),
    #     restaurant_type = Restaurant.TypeChoices.FRENCH,

    # )

    # print(restaurants)
    # print(connection.queries)


    # Inserting into Rating Table using the two ForeignKeys of User & Restaurant 
    restaurant = Restaurant.objects.first()
    user = User.objects.first()

    # Inserting into Rating Table using the two ForeignKeys of User & Restaurant
    # Rating.objects.create(user=user, restaurant=restaurant, rating=3)

    # Filtering
    # print(Rating.objects.filter(rating=3))
    # print(Rating.objects.filter(rating__gte=2)) # Using a Lookup
    # print(connection.queries)

    # 3 - Updating Database Records
    # print(restaurant.name)
    # restaurant.name = "Egyptian Cousines!"
    # restaurant.save()

    # print(restaurant)

    # 4 - Reverse Queries
    # print(restaurant.rating_set.all()) # Using the model itself
    #print(restaurant.ratings.all()) # Using the Model Related Name


    # Creating a Sale:
    # sale.objects.create(
    #     restaurant = Restaurant.objects.all()[1],
    #     income = 2.33,
    #     datetime = timezone.now()
    # )
    # sale.objects.create(
    #     restaurant = Restaurant.objects.last(),
    #     income = 1.55,
    #     datetime = timezone.now()
    # )
    # sale.objects.create(
    #     restaurant = Restaurant.objects.last(),
    #     income = 3.11,
    #     datetime = timezone.now()
    # )

    #print(restaurant.sales.all())

    # 5 - Fetch or Create:
    # print(Rating.objects.get_or_create(
    #     restaurant = restaurant,
    #     user = user,
    #     rating = 4,
    # ))

    # rating, created = Rating.objects.get_or_create(
    #     restaurant = restaurant,
    #     user = user,
    #     rating = 4,
    # )

    # Useful for new customer Register
    # if created:
    #     # Send a Welcome Email
    #     pass


    #Testing Validators
    rating = Rating(user=user, restaurant=restaurant, rating=10)

    rating.full_clean() #mandatory to run validators applies to models (without django form)
    rating.save()
    print(connection.queries)
