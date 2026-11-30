from django.shortcuts import render
from .models import Design

def home(request):
    designs = Design.objects.all()
    return render(request, 'index.html', {'designs': designs})