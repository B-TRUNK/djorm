from django.shortcuts import render, redirect
from .forms import RatingForm, RestaurantForm #Toggle between them in below form

def index(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST)
        if form.is_valid():
            #Approach 1 (Meta Class in forms.py)
            #form.save()
            #Option 2
            print(form.cleaned_data)
            return redirect('index')  # Redirect to the same page
    else:
        form = RestaurantForm()
    return render(request, 'index.html', {'form': form})
