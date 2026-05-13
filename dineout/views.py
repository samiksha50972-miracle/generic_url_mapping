from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def nagarjuna(request):
    return HttpResponse('This Is Resturant')


def ice_cream(request):
    return HttpResponse('this is icecream dineout')