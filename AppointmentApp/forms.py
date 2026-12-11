from django.forms import ModelForm, DateTimeInput, Textarea
from . import models
#======================Formulaire de création de rendez-vous=======================
class AppointmentForm(ModelForm):
    class Meta:
        model = models.Appointment
        fields = ["doctor", "patient", "appointment_date", "reason"]   # ni patient, ni status
        labels = {
            "doctor": "Médecin",
            "patient": "Patient",
            "appointment_date": "Date et heure",
            "reason": "Motif",
        }
        widgets = {
            "appointment_date": DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "reason": Textarea(attrs={"rows": 3}),
        }
