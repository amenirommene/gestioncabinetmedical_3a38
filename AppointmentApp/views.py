from django.shortcuts import render
from django.urls import reverse_lazy

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
# Create your views here.

class list_appointments(ListView):
    queryset = Appointment.objects.all().select_related('doctor', 'patient').order_by('-appointment_date')
    template_name = 'rdv/list_appointments.html'
    context_object_name = 'list'
    
    
class addAppointment(CreateView):
    model = Appointment
   # fields = ['doctor', 'patient', 'appointment_date', 'reason']
    form_class = AppointmentForm
    template_name = 'rdv/add_appointment.html'
    success_url = reverse_lazy('list_appointments')

class AppointmentUpdateView(UpdateView):
    fields = ["appointment_date", "reason"]          # pas de "status" : le patient ne peut pas le modifier
    #form_class=AppointmentForm
    template_name = "rdv/add_appointment.html"
    queryset = Appointment.objects.filter(status=Appointment.Status.PENDING)
    
    success_url=reverse_lazy("list_appointments")
class AppointmentDeleteView(DeleteView):
    model = Appointment
    template_name = "rdv/confirm_delete_appointment.html"
    success_url = reverse_lazy("list_appointments")      # redirection vers la liste des patient

    
