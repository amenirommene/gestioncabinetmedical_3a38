from AppointmentApp import views
from django.urls import path

urlpatterns = [
    path('list/',views.list_appointments.as_view(), name='list_appointments'),
    path('add/',views.addAppointment.as_view(), name='add_appointment'),
    path('update/<int:pk>/',views.AppointmentUpdateView.as_view(), name='update_appointment'),
    path('delete/<int:pk>/',views.AppointmentDeleteView.as_view(), name='delete_appointment'),
]
