from django.urls import path
from . import views

urlpatterns = [
    path('bonjour/<str:name>/', views.bonjour, name='bonjour'),
    path('medecins/', views.ListMedecin, name='list_medecin'),
    path('medecin/<int:doctor_id>/', views.DetailMedecin, name='detail_medecin'),
]
