from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from .models import Doctor, Patient
from django.views.generic import DetailView, ListView
# Create your views here.
def afficherBonjour(request):
    return HttpResponse('hello')
def afficherBonjour2(request, ref, name):
    return HttpResponse(f'hello {name} with reference {ref}')

def list_doctors(request):
    doctors = Doctor.objects.all()
    return render(request,'Accountapp/list_doctors.html', {'nom':'roua', 'list':doctors})

def details_doctor(request,id):
    try:
        doctor = Doctor.objects.get(id=id)
    except Doctor.DoesNotExist:
        return HttpResponse("Doctor not found", status=404)
    
  #  doctor = get_object_or_404(Doctor, id=id)
    contexte = {
        'doctor': doctor
    }
    return render(request,'Accountapp/details_doctor.html', contexte)

#=======================Class Based View=========================
class DoctorListView(ListView):
    model = Doctor
    template_name = 'Accountapp/list_doctors.html'
    context_object_name = 'list'
    
class PatientListView(ListView):
    queryset = Patient.objects.all().order_by('-last_name')
    template_name = 'Accountapp/list_patient.html'
    context_object_name = 'list'
    
class DoctorDetailsView(DetailView):
    model = Doctor
    template_name = 'Accountapp/details_doctor.html'
    context_object_name = 'doctor'