from django.shortcuts import render, get_object_or_404
from AccountApp.models import Patient
from AppointmentApp.models import Appointment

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