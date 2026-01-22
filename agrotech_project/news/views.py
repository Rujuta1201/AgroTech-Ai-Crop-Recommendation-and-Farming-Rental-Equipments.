import requests
from django.shortcuts import render

def news_home(request):
    # 1. API Configuration
    API_KEY = 'pub_da5c400f97704fa680cde6241726e7c6'
    user_query = request.GET.get('search', '').strip()
    selected_cat = request.GET.get('category', '').strip()

    # 2. Build Agriculture-Specific Query
    # Prepending 'agriculture' ensures results are always industry-relevant
    if user_query:
        search_query = f"agriculture {user_query}"
    elif selected_cat:
        cat_map = {
            'disease': 'crop disease OR plant pathology',
            'environment': 'soil health OR sustainable farming',
            'policy': 'farm subsidies OR agriculture policy',
            'practices': 'agronomy OR crop rotation',
            'tech': 'agtech OR precision agriculture'
        }
        search_query = cat_map.get(selected_cat, "agriculture")
    else:
        search_query = "agriculture farming"

    # NewsData.io URL (language=en to ensure readability)
    url = f'https://newsdata.io/api/1/news?apikey={API_KEY}&q={search_query}&language=en'

    articles_data = []

    # 3. Attempt to fetch live news
    try:
        response = requests.get(url, timeout=7)
        data = response.json()
        
        if data.get('status') == 'success' and data.get('results'):
            for item in data.get('results'):
                # Ensure we have the bare minimum for a readable card
                if item.get('title'):
                    articles_data.append({
                        'title': item.get('title'),
                        'description': item.get('description') or "Click to read the full report on this agricultural development.",
                        'image': item.get('image_url') or 'https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=800',
                        'url': item.get('link'),
                        'source': item.get('source_id') or "Agri News",
                        'date': item.get('pubDate', '')[:10]
                    })
    except Exception as e:
        print(f"API Fetch Error: {e}")

    # 4. GUARANTEED FALLBACK: If API fails or returns no results, show these:
    if not articles_data:
        articles_data = [
            {
                'title': 'New Hybrid Seeds Increase Yield by 20%',
                'description': 'A breakthrough in drought-resistant seed technology is showing promising results for small-scale farmers this season.',
                'image': 'https://images.unsplash.com/photo-1523348837708-15d4a09cfac2?w=800',
                'url': 'https://www.fao.org/news/en/',
                'source': 'Global Agri Insight',
                'date': '2026-01-21'
            },
            {
                'title': 'Sustainable Irrigation: The Future of Farming',
                'description': 'Exploring how precision water management is saving resources and boosting soil health across the country.',
                'image': 'https://images.unsplash.com/photo-1563514227147-6d2ff665a6a0?w=800',
                'url': 'https://www.agriculture.com/',
                'source': 'Farming Daily',
                'date': '2026-01-20'
            },
            {
                'title': 'Agri-Policy Update: New Export Incentives',
                'description': 'The government has announced new trade policies to support organic produce exports for the 2026-27 cycle.',
                'image': 'https://images.unsplash.com/photo-1500937386664-56d1dfef3854?w=800',
                'url': 'https://www.reuters.com/markets/commodities/',
                'source': 'Reuters Agri',
                'date': '2026-01-19'
            }
        ]

    context = {
        'articles': articles_data,
        'query': user_query,
        'selected_category': selected_cat,
        'categories': [
            ('disease', 'Plant Disease'),
            ('environment', 'Environment'),
            ('policy', 'Policy & Economy'),
            ('practices', 'Farming Practices'),
            ('tech', 'Agri-Tech'),
        ]
    }
    return render(request, 'news/index.html', context)