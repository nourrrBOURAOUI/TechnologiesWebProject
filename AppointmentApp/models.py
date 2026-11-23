from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.
class Appointment(models.Model):

    reason = models.TextField()
    
    prescription = models.FileField(
        upload_to='prescriptions/', 
        null=True, 
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
)
   # status=models.CharField(
     #   max_length=20,
      #  choices=[('pending', 'Pending'), ('confirmed', 'Confirmed'), ('completed', 'Completed')],
      #  default='pending')
    class Status(models.TextChoices):
        PENDING = 'pending', 'en attente'
        CONFIRMED = 'confirmed', 'confirmé'
        CANCELLED = 'cancelled', 'annulé'
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unicite_appointment_doctor_time',
                violation_error_message="Le docteur a déjà un rdv à cette date et heure."
            )
            
        ]
        ordering = ['appointment_date']

    def clean(self):
        modified_date=self._state.adding or (
            Appointment.objects.filter(pk=self.pk,appointment_date=self.appointment_date).exists()
        )
        if modified_date and self.appointment_date < timezone.now():
            raise ValidationError("La date du rendez-vous doit être dans le futur.")
    def __str__(self):
        return f"Rendez-vous du {self.appointment_date} avec le Dr. {self.doctor.username} pour le patient {self.patient.username}"
        


    