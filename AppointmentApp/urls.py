from django.urls import path, re_path
from . import views

urlpatterns = [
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
]