import datetime
import requests
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

def get_real_market_prices():
    """
    Fetches live commodity prices from the Open Data Government API.
    """
    # Replace 'YOUR_API_KEY' with your actual key from data.gov.in
    api_key = "YOUR_API_KEY"
    url = f"https://api.data.gov.in/resource/9ef2731d-91f2-4572-ad30-37a1edeb1291?api-key={api_key}&format=json"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        # Returns the first 5 records to keep the dashboard clean
        return data.get('records', [])[:5]
    except Exception as e:
        print(f"Market API Error: {e}")
        # Fallback mock data if API fails or key is missing
        return [
            {'commodity': 'Wheat', 'modal_price': '2450', 'market': 'Regional'},
            {'commodity': 'Mustard', 'modal_price': '5100', 'market': 'Regional'},
            {'commodity': 'Soybean', 'modal_price': '4800', 'market': 'Regional'},
        ]

@login_required(login_url='login')
def home(request):
    """
    Main dashboard view logic.
    """
    # 1. Automatic Seasonal Logic
    month = datetime.datetime.now().month
    if 3 <= month <= 6:
        season = "Summer (Kharif)"
        crops = ["Rice", "Maize", "Cotton", "Groundnut"]
    elif 7 <= month <= 10:
        season = "Monsoon"
        crops = ["Soybean", "Turmeric", "Pulses"]
    else:
        season = "Winter (Rabi)"
        crops = ["Wheat", "Mustard", "Barley", "Gram"]

    # 2. Fetch Live Market Data
    market_prices = get_real_market_prices()

    # 3. Get session data
    farm_size = request.session.get('farm_size', 5.0)
    
    context = {
        'user': request.user.username,
        'full_name': request.user.get_full_name() or request.user.username,
        'farm_size': farm_size,
        'season': season,
        'suggested_crops': crops,
        'market_prices': market_prices,
        'last_updated': datetime.datetime.now().strftime("%I:%M %p")
    }
    return render(request, 'dashboard/index.html', context)

@login_required(login_url='login')
def get_weather_analysis(request):
    """
    API endpoint for the Weather Card (called via JavaScript).
    """
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')

    # Simulation of analysis based on coordinates
    weather_data = {
        'temp': 27,
        'condition': 'Warm & Humid',
        'recommendations': [
            '🌡️ Temperature is rising: Increase irrigation for early-stage crops.',
            '🌱 Optimal humidity for ' + (request.session.get('current_suggestion', 'Rice')),
            '⚠️ Avoid nitrogen spray during the next 4 hours due to wind speed.'
        ]
    }
    return JsonResponse(weather_data)

@login_required(login_url='login')
def update_farm_size(request):
    if request.method == 'POST':
        new_size = request.POST.get('farm_size')
        if new_size:
            request.session['farm_size'] = float(new_size)
        return redirect('dashboard_home')
    return redirect('dashboard_home')