from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView, CreateView, DetailView
from AccountApp.models import Specialty, Doctor
from django.shortcuts import render, get_object_or_404

# Vue bonjour
def bonjour(request, name):
    return HttpResponse(f"Bonjour {name}!")

def ListMedecin(request):
    medecins = Doctor.objects.all().order_by('username')
    return render(request, 'accounts/list_medecins.html', {
        'medecins': medecins
    })

def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    rendez_vous = doctor.appointments.select_related('patient').all()

    return render(request, 'accounts/detail_medecin.html', {
        'doctor': doctor,
        'rendez_vous': rendez_vous,
    })

# Liste des spécialités
class SpecialtyListView(ListView):
    model = Specialty
    template_name = "accounts/liste.html"
    context_object_name = "specialties"


# Ajouter une spécialité
class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = "accounts/add_specialty.html"
    fields = '__all__'


# Détails d'une spécialité
class DetailSpecialtyView(DetailView):
    model = Specialty
    template_name = "accounts/detail_specialty.html"
    context_object_name = "spec"

