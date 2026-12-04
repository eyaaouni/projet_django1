from django.http import HttpResponse
from django.shortcuts import render

from .models import Doctor

def home(request):
    return HttpResponse("<h1>Bonjour, bienvenue sur le site de gestion du cabinet médical !</h1>")
def doctor_list(request):
    doctorsList = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'doctors': doctorsList})
