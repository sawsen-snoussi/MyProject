from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from .models import Appointment

class DateRangeFilter(admin.SimpleListFilter):
    title = "Période"
    parameter_name = "date_range"

    def lookups(self, request, model_admin):
        return (
            ('today', "Aujourd'hui"),
            ('this_week', "Cette semaine"),
            ('upcoming', "À venir"),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)

        elif self.value() == 'this_week':
            start_week = today - timedelta(days=today.weekday())
            end_week = start_week + timedelta(days=6)

            return queryset.filter(
                appointment_date__date__range=(start_week, end_week)
            )

        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)

        return queryset

class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0

@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirm_appointments(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


@admin.action(description="Annuler les rendez-vous sélectionnés")
def cancel_appointments(modeladmin, request, queryset):
    queryset.update(status='CANCELLED')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'appointment_date',
        'doctor',
        'patient',
        'duration_minutes',
        'status',
    )
    list_filter = (
        'status',
        'doctor',
        DateRangeFilter,
    )

    search_fields = (
        'patient__last_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__license_number',
    )

    ordering = ('-appointment_date',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ("Participants", {
            "fields": ("doctor", "patient")
        }),
        ("Planification", {
            "fields": (
                "appointment_date",
                "duration_minutes",
                "status",
            )
        }),
        ("Dossier", {
            "fields": ("reason", "prescription")
        }),
        ("Suivi", {
            "fields": ("created_at", "updated_at")
        }),
    )
    actions = [
        confirm_appointments,
        cancel_appointments,
    ]
    date_hierarchy = 'appointment_date'

    list_select_related = ('patient', 'doctor')

    list_per_page = 20
