from django.urls import path
from Accountapp import views
urlpatterns = [
    path('bonjour/', views.afficherBonjour, name="route_bonjour" ),
    path('bonjour/<int:ref>/<str:name>', views.afficherBonjour2, name="route_bonjour2" ),
    path('doctorlist/', views.list_doctors, name="route_list_doctors" ),
    path('doctor/details/<int:id>', views.details_doctor, name="route_details_doctor" ),
    path('doctorlistview/', views.DoctorListView.as_view(), name="route_list_doctors_view" ),
    path('patientlistview/', views.PatientListView.as_view(), name="route_list_patients_view" ),
     path('doctor/detailsview/<int:pk>', views.DoctorDetailsView.as_view(), name="route_details_doctor_view" ),
]
