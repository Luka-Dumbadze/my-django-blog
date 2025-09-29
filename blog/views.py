from django.shortcuts import render

# Create your views here.
# blog/views.py

from django.http import HttpResponse

def about_page(request):
    return HttpResponse("This is the about page.")