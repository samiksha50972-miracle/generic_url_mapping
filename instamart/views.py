from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Drinks(request):
    return HttpResponse('This is Drink')


def ice_cream(request):
    return HttpResponse('this is icecream instamart')