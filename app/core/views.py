from django.shortcuts import render
from django.http import JsonResponse
from django.core.cache import cache

def home(request):
    # Test Redis cache
    cache_key = 'visit_count'
    visits = cache.get(cache_key, 0)
    visits += 1
    cache.set(cache_key, visits, timeout=3600)
    
    context = {
        'message': 'Welcome to Django!',
        'visits': visits,
    }
    return render(request, 'home.html', context)
