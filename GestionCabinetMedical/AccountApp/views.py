from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import CreateView, ListView

from .models import Doctor

def home(request, classe):
    return HttpResponse(f"<h1>Bonjour, bienvenue {classe} sur le site de gestion du cabinet médical !</h1>")
def doctor_list(request):
    doctorsList = Doctor.objects.all()
    context = {
        'doctors': doctorsList
    }
    return render(request, 'Account/doctor_list.html', context)

class DoctorListView(ListView):
    model = Doctor
    template_name = 'Account/doctor_list.html'
    context_object_name = 'doctors'

def doctorDetail(request, doctor_id):

    doctor = get_object_or_404(Doctor, id=doctor_id)

    context = {
        'doctor': doctor,
        'rdvs': doctor.appointments.all()
    }

    return render(request, 'Account/doctor_details.html', context)

class createDoctorView(CreateView):
    model = Doctor
    fields = ['first_name', 'last_name', 'email', 'license_number', 'phone', 'specialties']
    template_name = 'Account/form.html'
    form_class = 'GestionCabinetMedical.AccountApp.forms.doctorForm'