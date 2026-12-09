
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST

from AccountApp.models import Specialty, Doctor, Patient
from AppointmentApp.models import Appointment


# Vue bonjour
def bonjour(request, name):
    return HttpResponse(f"Bonjour {name}!")


# Liste des médecins
class ListMedecin(ListView):
    model = Doctor
    template_name = 'accounts/list_medecins.html'
    context_object_name = 'medecins'
    ordering = ['username']


# Détails d'un médecin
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


# Q9 : Liste des patients
class ListPatient(ListView):
    model = Patient
    template_name = 'accounts/list_patients.html'
    context_object_name = 'patients'
    ordering = ['username']


# Q9.2 : Rendez-vous d'un patient
class MesRdv(ListView):
    model = Appointment
    template_name = 'appointments/mes_rdv.html'
    context_object_name = 'rendez_vous'

    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient,
            id=self.kwargs['patient_id']
        )

        return Appointment.objects.filter(
            patient=self.patient
        ).order_by('appointment_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


# Q10 : Modifier un rendez-vous
class UpdateRdv(UpdateView):
    model = Appointment
    template_name = 'appointments/update_rdv.html'
    context_object_name = 'rdv'
    fields = ['appointment_date', 'reason']

    def get_queryset(self):
        return Appointment.objects.filter(
            patient_id=self.kwargs['patient_id'],
            status=Appointment.Status.PENDING
        )

    def get_success_url(self):
        return reverse(
            'mes_rdv',
            kwargs={'patient_id': self.object.patient_id}
        )


# Q11 : Annuler un rendez-vous
@require_POST
def AnnulerRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(
        Appointment,
        id=rdv_id,
        patient_id=patient_id
    )

    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=['status'])

    return redirect('mes_rdv', patient_id=patient_id)


# Q12 : Supprimer un rendez-vous
class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'appointments/confirm_delete.html'
    context_object_name = 'rdv'
    success_url = reverse_lazy('list_patient')

    def get_queryset(self):
        return Appointment.objects.filter(
            patient_id=self.kwargs['patient_id']
        )
