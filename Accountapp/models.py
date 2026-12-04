from django.utils import timezone
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
#==============méthode============
phone_validator = RegexValidator(r'^\d{8}$', 'Le numéro de téléphone doit contenir exactement 8 chiffres.')
def validate_past_date(value):  
    if value >= timezone.localdate(): 
        raise ValidationError( 
            "La date de naissance doit être antérieure à la date du jour."  
        )
# Create your models here.
class User(AbstractUser):
    pass

class Speciality(models.Model):
    name = models.CharField(max_length=50)
    class Meta:
            verbose_name="Speciality"
            verbose_name_plural="Specialities"
    def __str__(self):
        return  f"Dr {self.id} {self.name}"
class Doctor(User):
    license_number = models.CharField(unique=True, max_length=6, validators=[MinLengthValidator(6)])
    spacialities = models.ManyToManyField(Speciality, related_name='doctors')
    phone=models.CharField(null=True, validators=[phone_validator])
    class Meta:
        verbose_name="Doctor"
        verbose_name_plural="Doctors"
    def __str__(self): return self.username
class Patient(User):
    national_id = models.CharField(unique=True, max_length=8)
    birth_date = models.DateField(validators=[validate_past_date])  # Validation de la date de naissance
    class Meta:
            verbose_name="Patient"
            verbose_name_plural="Patients"
    def __str__(self):
        return self.national_id
    # Add any additional fields specific to doctors