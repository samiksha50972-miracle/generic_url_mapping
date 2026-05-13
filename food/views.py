from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def chicken(request):
    return HttpResponse('This Is Chicken')

def ice_cream(request):
    return HttpResponse('this is icecream food')