from django.contrib import admin

from AccountApp.models import Doctor
from AppointmentApp.models import Appointment

@admin.action(description="make app confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status='confirmed')
# Register your models here.
#admin.site.register(Appointment)
@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    actions = [confirmed_appointments]
    #inlines = [DoctorPerso]
    list_display = ('id', 'reason', 'status', 'duration_minutes', 'appointment_date', 'doctor', 'patient')
    list_filter=("status","appointment_date")
    list_editable=('status',)
    search_fields = ('reason','status')
    list_per_page = 2
    ordering=('-appointment_date',)
    readonly_fields=("created_at","updated_at")
    fieldsets = (
        ("Description",{
            "fields":('reason','status','prescription')
        }),
        ("Date And Duration",{
            "fields":("appointment_date","duration_minutes")
        }),
        ("Doctor And Patient",{
            "fields":("patient","doctor")
        }),
        ("Planification",{
            "fields":("created_at","updated_at" )
        })
    )



