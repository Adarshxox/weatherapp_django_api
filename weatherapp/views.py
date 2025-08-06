from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

def home(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'kochi'

    # Weather API setup
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=1da465ee0c606f6676f3cb4d310d5782"
    PARAMS = {'units': 'metric'}

    # Google Custom Search API setup
    API_KEY = 'AIzaSyBWUFf5DApfMfLpkvufX_BUBPXRaks2lZ4'
    SEARCH_ENGINE_ID = '52bfe8405368f481d'
    query = city + " 1920x1080"
    search_url = f"https://www.googleapis.com/customsearch/v1?key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&searchType=image&imgSize=xlarge"

    # Default image in case of failure
    exception_occurred = False
    image_urls = "https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600"

    try:
        # Try to get city image
        image_data = requests.get(search_url).json()
        search_items = image_data.get('items', [])
        if search_items:
            image_urls = search_items[0]['link']
        else:
            print("❌ No images found for", query)
            exception_occurred = True

        # Try to get weather
        weather_data = requests.get(weather_url, PARAMS).json()
        description = weather_data['weather'][0]['description']
        icon = weather_data['weather'][0]['icon']
        temp = weather_data['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': exception_occurred,
            'image_urls': image_urls
        })

    except:
        exception_occurred = True
        messages.error(request, 'City not found or image fetch failed.')
        day = datetime.date.today()
        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': 'kochi',
            'exception_occurred': True,
            'image_urls': image_urls
        })



    # API_KEY = 'AIzaSyBWUFf5DApfMfLpkvufX_BUBPXRaks2lZ4'

    # SEARCH_ENGINE_ID = 'AIzaSyART8vaas6JtTUUIwhTp5GOe7ySYaBWcmc'