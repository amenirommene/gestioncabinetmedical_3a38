from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def afficherBonjour(request):
    return HttpResponse('hello')

def list_doctors(request):
    return render(request,'Accountapp/list_doctors.html', {'nom':'roua'})
