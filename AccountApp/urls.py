from django.urls import path
from .views import *
from django.contrib.auth.views import LoginView, LogoutView
urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('doctors/', ListDoctorsView.as_view(), name='listDoctors'),
    path('doctors/<int:id>/', detailDoctor, name='detailDoctor'),
    path('doctors/create/', AddDoctorView.as_view(), name='createDoctor'),
    path('patients/', ListPatientsView.as_view(), name='listPatients'),
    path('patients/<int:id>/appointments/', MesRdvs.as_view(), name='mesRdvs'),
    path('patients/<int:pk>/update/', UpdateAppointmentView.as_view(), name='updateAppointment'),
    path('patients/<int:pk>/delete/', DeleteAppointmentView.as_view(), name='deleteAppointment'),
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),   
    path('patients/register/',PatientCreationView.as_view(),name='registerPatient')
]
