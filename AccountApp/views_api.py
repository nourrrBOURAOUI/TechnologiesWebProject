from rest_framework import viewsets

from AccountApp.models import Patient, Specialty
from AccountApp.serializers import PatientSerializer, SpecialitySerializer
class SpecialityViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialitySerializer
    
class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer