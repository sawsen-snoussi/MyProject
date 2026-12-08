
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Doctor, Patient, Specialty
from AppointmentApp.admin import AppointmentInline

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
    ("Informations personnelles", {
        "fields": (
            "first_name",
            "last_name",
            "email",
        )
    }),
)
    list_display = (
        'username',
        'first_name',
        'last_name',
        'email',
        'is_staff',
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'email',
    )


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    fieldsets = (
    ("Compte", {
        "fields": (
            "username",
            "first_name",
            "last_name",
            "email",
            "phone",
        )
    }),
    ("Médecin", {
        "fields": (
            "license_number",
            "specialties",
        )
    }),
)
    list_display = (
        'username',
        'first_name',
        'last_name',
        'license_number',
        'phone',
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'license_number',
        'phone',
    )
    list_filter = ('specialties',)
    ordering = ('last_name',)
    filter_horizontal = ('specialties',)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    inlines = [AppointmentInline]
    fieldsets = (
    ("Compte", {
        "fields": (
            "username",
            "first_name",
            "last_name",
            "email",
            "phone",
        )
    }),
    ("Patient", {
        "fields": (
            "national_id",
            "birth_date",
        )
    }),
)
    list_display = (
        'username',
        'first_name',
        'last_name',
        'national_id',
        'phone',
        'birth_date',
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'national_id',
        'phone',
    )

    list_filter = ('birth_date',)


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)
