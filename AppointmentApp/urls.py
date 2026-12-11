from AppointmentApp import views
from django.urls import path

urlpatterns = [
    path('list/',views.list_appointments.as_view(), name='list_appointments'),
    path('add/',views.addAppointment.as_view(), name='add_appointment'),
]
