
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

from AccountApp.models import Doctor, Patient


class Appointment(models.Model):

    reason = models.TextField()

    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/'
    )

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    duration_minutes = models.PositiveIntegerField(default=30)

    appointment_date = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    def clean(self):
        if self.appointment_date and self.appointment_date <= timezone.now():
            raise ValidationError(
                "La date du rendez-vous doit être dans le futur."
            )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date'
            )
        ]
        ordering = ['appointment_date']

    def __str__(self):
        return f"{self.patient} - {self.doctor} - {self.appointment_date}"
