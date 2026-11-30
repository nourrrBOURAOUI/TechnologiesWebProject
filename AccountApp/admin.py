from django.contrib import admin

from AccountApp.models import *
import AppointmentApp
from django.contrib.auth.admin import UserAdmin
# Register your models here.
#admin.site.register(User)
#admin.site.register(Doctor)
#admin.site.register(Patient)
#admin.site.register(Specialty)
class AppointmentStacked(admin.TabularInline):
    model = AppointmentApp.models.Appointment
    extra = 1
    
@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
            
        return super().save_model(request, obj, form, change)
    list_display = ('id', 'username', 'first_name', 'last_name', 'license_number', 'phone')
    inlines = [AppointmentStacked]
    search_fields = ('username', 'first_name', 'last_name', 'license_number')
    list_filter = ('specialties',)
    list_editable=('phone',)
    readonly_fields=("created_at","updated_at")
    fieldsets = (
        ("Personal Info",{
            "fields":('username','first_name','last_name','email','password')
        }),
        ("Professional Info",{
            "fields":("license_number","phone","specialties")
        }),
        ("Planification",{
            "fields":("created_at","updated_at" )
        })
    )
    ordering=('-created_at',)
    
@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):
    list_display = ('national_id', 'username', 'first_name', 'last_name', 'phone', 'birth_date')
    ordering=('-created_at',)
    search_fields = ('username', 'first_name', 'last_name', 'national_id')
    list_editable =('phone',)
    readonly_fields=("created_at","updated_at")
    fieldsets = (
        ("Personal Info",{
            "fields":('national_id','username','first_name','last_name','email')
        }),
        ("Contact Info",{
            "fields":("phone","birth_date")
        }),
        ("Planification",{
            "fields":("created_at","updated_at" )
        })
    )
@admin.register(Specialty)
class SpecialtyAdminPerso(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    list_editable=('name',)
    
@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets=UserAdmin.add_fieldsets + (
        ('Information',{'fields':('email','first_name','last_name')}),
    )