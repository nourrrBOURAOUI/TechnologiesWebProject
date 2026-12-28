from django.http import  HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from AccountApp.models import *
from django.shortcuts import get_object_or_404, render

from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm
from AccountApp.forms import InscriptionPatientForm
from django.contrib.auth.mixins import LoginRequiredMixin   
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request, name):
    return HttpResponse(f"*****Welcome {name}!!*****")
'''
def listDoctors(request):
    liste=Doctor.objects.all()
    return render(request, 'accounts/liste.html', {'doctors': liste})
    '''
@login_required
def detailDoctor(request,id):
    try:
        doctor=Doctor.objects.get(id=id)
        liste_app=doctor.appointments.all()
    except Doctor.DoesNotExist:
            return HttpResponse("Doctor not found")
    return render(request, 'accounts/detail_doctor.html', {'doctor': doctor, 'liste': liste_app})
class ListDoctorsView(ListView):
    model = Doctor
    template_name = 'accounts/liste.html'
    context_object_name = 'doctors'
    
class AddDoctorView(CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    fields = '__all__'
    success_url = reverse_lazy('listDoctors')
    
class ListPatientsView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'
class MesRdvs(LoginRequiredMixin, ListView):
    model = Appointment
    context_object_name = 'rendezvous'
    template_name = 'accounts/mes_rdv.html'
    def get_queryset(self):
        self.patient=get_object_or_404(Patient, id=self.kwargs['id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context
class UpdateAppointmentView(LoginRequiredMixin, UpdateView):
    model = Appointment
    template_name = 'accounts/formAppointment.html'
    #fields = ['appointment_date','status']
    form_class = AppointmentForm
    def get_success_url(self):
        
        return reverse_lazy('mesRdvs', args=[self.object.patient.id])
    
class DeleteAppointmentView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_delete.html'
    def get_success_url(self):
        return reverse_lazy('mesRdvs', args=[self.object.patient.id])
class PatientCreationView(CreateView):
    model=Patient
    template_name='accounts/patientForm.html'
    form_class= InscriptionPatientForm
    success_url=reverse_lazy('login')
    
