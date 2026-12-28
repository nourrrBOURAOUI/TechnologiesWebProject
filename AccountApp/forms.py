from django.contrib.auth.forms import UserCreationForm
from AccountApp.models import *
from django import forms
class InscriptionPatientForm(UserCreationForm):
    class Meta():
        model=Patient
        fields=('username','first_name','last_name','email','national_id','phone','birth_date')
        labels={
            'national_id':'identifiant national'
        }
        widgets={
            'birth_date':forms.DateInput(attrs={'type':'date'}),
        }
    
        