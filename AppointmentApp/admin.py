from datetime import timedelta

from django.contrib import admin, messages
from django.db.models.aggregates import Sum
from django.utils import timezone

from AppointmentApp.models import Appointment
#AppointmenInline : permet d'accéder aux rendez-vous à partir du patinet/doctor ça dépend où je l'appelle
class AppointmentInline(admin.TabularInline): #StackedInline
  model = Appointment
  extra = 0  # N'ajoute pas de ligne vide par défaut
  fields = ("doctor", "status", "appointment_date", "duration_minutes")
  #readonly_fields = ("created_at", "updated_at")
# Register your models here.

#@admin.action(description='Confirmer les rendez-vous sélectionnés')
#def confirm_appointments(self, request, queryset):
#   count= queryset.update(status=Appointment.Status.CONFIRMED)
#  self.message_user(
#          request, f"{count} RDV(s) confirmé(s).", messages.SUCCESS
#       )


#@admin.action(description='Annuler les rendez-vous sélectionnés')
#def cancel_appointments(self, request, queryset):
#    count= queryset.update(status=Appointment.Status.CANCELLED)
#    self.message_user(
#        request, f"{count} RDV(s) annulé(s).", messages.SUCCESS
#    )

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "appointment_date", "doctor__first_name", "patient",
        "status", "duration_minutes", 
       # "doctor_confirmed_minutes_today",
    )
    list_per_page = 10
    ordering = ('appointment_date',)
    list_filter = ("status", "doctor")
    # autocomplete marche avec manytomanyfield, onetone and foreignkey
  #  autocomplete_fields = ["doctor", "patient"]
    search_fields = ["patient__last_name", "patient__national_id", "doctor__last_name", "doctor__license_number"]
    #auton_now_add et auto_now sinon je ne peux pas les afficher dans un form => erreur
    readonly_fields = ("created_at", "updated_at") 
 #   actions = [confirm_appointments, cancel_appointments]
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )


