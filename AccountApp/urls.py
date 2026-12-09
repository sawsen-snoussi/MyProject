
from django.urls import path
from . import views
from AppointmentApp import views as appointment_views

urlpatterns = [
    # Partie IV
    path('bonjour/<str:name>/', views.bonjour, name='bonjour'),
    path('medecins/', views.ListMedecin.as_view(), name='list_medecin'),
    path('medecin/<int:doctor_id>/', views.DetailMedecin, name='detail_medecin'),

    # Partie V
    path('patients/', views.ListPatient.as_view(), name='list_patient'),

    path(
        'patient/<int:patient_id>/mes-rdv/',
        views.MesRdv.as_view(),
        name='mes_rdv'
    ),

    path(
        'patient/<int:patient_id>/rendez-vous/<int:pk>/modifier/',
        appointment_views.UpdateRdv.as_view(),
        name='update_rdv'
    ),
    
    path(
        'patient/<int:patient_id>/rendez-vous/<int:rdv_id>/annuler/',
        views.AnnulerRdv,
        name='annuler_rdv'
    ),

    path(
        'patient/<int:patient_id>/rendez-vous/<int:pk>/supprimer/',
        views.DeleteRdv.as_view(),
        name='delete_rdv'
    ),
]
