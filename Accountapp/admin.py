from django.contrib import admin
from Accountapp.models import User, Patient, Doctor, Speciality
from django.contrib.auth.admin import UserAdmin

# Register your models here.
@admin.register(User)
class CustomeUserAdmin(UserAdmin):
    add_fieldsets= UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('national_id', 'birth_date', 'phone')}),
        )

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name','first_name', 'license_number','phone',)
    list_filter = ('spacialities',)  
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    pass
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)