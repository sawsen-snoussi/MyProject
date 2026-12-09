from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('AccountApp.urls')),
    path('rdv/', include('AppointmentApp.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]