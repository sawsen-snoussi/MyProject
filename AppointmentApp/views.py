
from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse
from AccountApp.models import Patient
from AppointmentApp.models import Appointment
from .forms import AppointmentForm


# Partie IV : Liste des rendez-vous selon le statut
def ListRendezVous(request, status):
    statuts = {
        'en-attente': Appointment.Status.PENDING,
        'confirme': Appointment.Status.CONFIRMED,
        'annule': Appointment.Status.CANCELLED,
    }

    rendez_vous = Appointment.objects.filter(status=statuts[status])

    return render(request, 'appointments/list_rendez_vous.html', {
        'rendez_vous': rendez_vous,
        'status': status,
    })


# Partie IV : Détails d'un rendez-vous
def DetailRdv(request, patient_id, rdv_id):
    patient = get_object_or_404(Patient, id=patient_id)

    rdv = get_object_or_404(
        Appointment,
        id=rdv_id,
        patient=patient
    )

    return render(request, 'appointments/detail_rdv.html', {
        'patient': patient,
        'rdv': rdv,
    })


# Q10 : Modifier un rendez-vous
class UpdateRdv(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/update_rdv.html'
    context_object_name = 'rdv'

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


# Q13 : Liste de tous les rendez-vous
class ListRendezVousView(ListView):
    model = Appointment
    template_name = 'appointments/list_appointments.html'
    context_object_name = 'rendez_vous'
    ordering = ['appointment_date']


# Q14 : Détails d'un rendez-vous
class DetailRendezVousView(DetailView):
    model = Appointment
    template_name = 'appointments/detail_appointment.html'
    context_object_name = 'rdv'


# Q15 : Prendre un rendez-vous
class PrendreRdv(CreateView):
    model = Appointment
    template_name = 'appointments/prendre_rdv.html'
    fields = ['doctor', 'appointment_date', 'reason']

    def form_valid(self, form):
        patient = get_object_or_404(
            Patient,
            id=self.kwargs['patient_id']
        )

        form.instance.patient = patient
        form.instance.status = Appointment.Status.PENDING

        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'mes_rdv',
            kwargs={'patient_id': self.kwargs['patient_id']}
        )
