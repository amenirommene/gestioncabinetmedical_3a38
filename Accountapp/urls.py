from django.urls import path
from Accountapp import views
urlpatterns = [
    path('bonjour', views.afficherBonjour, name="route_bonjour" ),
    path('doctorlist', views.list_doctors, name="route_list_doctors" )
]
