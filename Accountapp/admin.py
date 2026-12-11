from django.contrib import admin
from Accountapp.models import User, Patient, Doctor, Speciality
from django.contrib.auth.admin import UserAdmin

# Register your models here.
@admin.register(User)
class CustomeUserAdmin(UserAdmin):
    list_display = ('id', 'username', 'first_name', 'last_name', 'is_staff', 'is_active')
    add_fieldsets= UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name')}),
        )

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ( 'id','license_number','last_name','first_name','phone',)
    list_filter = ('spacialities',)  
    search_fields = ('last_name', 'first_name', 'license_number')
    fieldsets = ('Informations: ', {'fields':('username','first_name','last_name','license_number', 'spacialities')}),
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    search_fields = ('last_name', 'first_name', 'national_id')
    fieldsets = ('Informations: ', {'fields':('username','first_name','last_name','national_id', 'birth_date')}),
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)