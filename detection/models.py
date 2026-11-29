from django.db import models

class DetectionRecord(models.Model):
    image = models.ImageField(upload_to='uploads/')
    disease_name = models.CharField(max_length=150, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    status = models.CharField(max_length=20, default='Pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.disease_name or "Pending prediction"