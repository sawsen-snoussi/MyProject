
from django.urls import path, re_path
from . import views

urlpatterns = [
    # Partie IV
    re_path(
        r'^rendez-vous/(?P<status>en-attente|confirme|annule)/$',
        views.ListRendezVous,
        name='list_rendez_vous'
    ),

    path(
        'patient/<int:patient_id>/rendez-vous/<int:rdv_id>/',
        views.DetailRdv,
        name='detail_rdv'
    ),

    # Partie V - Q13
    path(
        'rendez-vous/',
        views.ListRendezVousView.as_view(),
        name='appointments_list'
    ),

    # Partie V - Q14
    path(
        'detail/<int:pk>/',
        views.DetailRendezVousView.as_view(),
        name='appointment_detail'
    ),

    # Partie V - Q15
    path(
        'patient/<int:patient_id>/nouveau/',
        views.PrendreRdv.as_view(),
        name='prendre_rdv'
    ),
]
