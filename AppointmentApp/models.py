from django.utils import timezone
from django.core.exceptions import ValidationError
from django.db import models
from django.core.validators import FileExtensionValidator
# Create your models here.
class Appointment(models.Model):
    #Enumération pour le statut du rendez-vous
    class Status(models.TextChoices):
        PENDING = 'Pending', 'En attente'
        CONFIRMED = 'Confirmed', 'Confirmé'
        CANCELLED = 'Cancelled', 'Annulé'
    patient = models.ForeignKey('Accountapp.Patient', on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey('Accountapp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    reason = models.TextField(max_length=255)
    prescription = models.FileField(upload_to='prescriptions/', blank=True, 
                                    null=True, validators=[FileExtensionValidator(allowed_extensions=['pdf'])])
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)  # Durée par défaut de 30 minutes
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()

    def clean(self):
        # Vérification que la date du rendez-vous n'est pas dans le passé
        super().clean()  # Appel de la méthode clean du parent pour s'assurer que les autres validations sont effectuées
        if self.appointment_date and self.appointment_date < timezone.now():
            raise ValidationError("La date du rendez-vous ne peut pas être dans le passé.")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['doctor', 'appointment_date'], name='unique_doctor_appointment_date')
        ]
    def __str__(self):
        return f"Appointment {self.id} - Patient: {self.patient.first_name} {self.patient.last_name}, Doctor: {self.doctor.first_name} {self.doctor.last_name}, Date: {self.appointment_date}"