from django.shortcuts import render
from .models import Album

# Create your views here.

def index(request):
    albums = Album.objects.all()
    context={
        'albums': albums
    }
    return render(request, 'index.html', context)

def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')