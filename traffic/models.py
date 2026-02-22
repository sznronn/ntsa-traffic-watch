from django.db import models
from django.contrib.auth.models import User


class Area(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name


class Incident(models.Model):
    INCIDENT_TYPES = [
        ('ACCIDENT', 'Accident'),
        ('JAM', 'Traffic Jam'),
        ('ROADBLOCK', 'Road Block'),
        ('POLICE', 'Police Check'),
        ('OTHER', 'Other'),
    ]
    
    SEVERITY_LEVELS = [
        (1, 'Low'),
        (2, 'Medium'),
        (3, 'High'),
        (4, 'Critical'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    incident_type = models.CharField(max_length=20, choices=INCIDENT_TYPES, default='OTHER')
    severity = models.IntegerField(choices=SEVERITY_LEVELS, default=2)
    area = models.ForeignKey(Area, on_delete=models.CASCADE)
    location_description = models.CharField(max_length=255)
    reported_by = models.ForeignKey(User, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} - {self.area.name}"
    
    class Meta:
        ordering = ['-created_at']