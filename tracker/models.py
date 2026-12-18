from django.db import models
from django.utils import timezone

class JobApplication(models.Model):
    # dropdown options for the status field
    STATUS_CHOICES = (
        ('Applied', 'Applied'),
        ('Assessment', 'Assessment'),
        ('Interview', 'Interview'),
        ('Offer', 'Offer'),
        ('Rejected', 'Rejected'),
    )

    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Applied')
    date_applied = models.DateField(default=timezone.now)
    job_link = models.URLField(blank=True, null=True) # blank=True means it's optional

    # defines how to display the object in the admin panel
    def __str__(self):
        return f"{self.company} - {self.role}"
