import datetime

from django.contrib import admin

from AccountApp.models import Doctor
from AppointmentApp.models import Appointment

from django.utils import timezone
class DateAppointmentFilter(admin.SimpleListFilter ):
    title ="date du rdv"
    parameter_name = "filter"
    def lookups(self, request, model_admin):
        return [
            ('today', 'Today'),
            ('upcoming', 'Upcoming Appointments'),
            ('week', 'this Week'),
        ]
    def queryset(self, request, queryset):
        today = timezone.now()   
        if self.value() == 'today':
            return queryset.filter(appointment_date=today)
        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=today)
        elif self.value() == 'week':
            start=today-datetime.timedelta(days=today.weekday())
            end = start + datetime.timedelta(days=6)
            return queryset.filter(appointment_date__range=(start, end))
        return queryset
@admin.action(description="make app confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status='confirmed')
@admin.action(description="make app canceled")
def canceled_appointments(modeladmin, request, queryset):
    queryset.update(status='canceled')
# Register your models here.
#admin.site.register(Appointment)
@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    actions = [confirmed_appointments, canceled_appointments]
    #inlines = [DoctorPerso]
    list_display = ('id', 'reason', 'status', 'duration_minutes', 'appointment_date', 'doctor', 'patient')
    list_filter=("status","appointment_date",DateAppointmentFilter)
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



