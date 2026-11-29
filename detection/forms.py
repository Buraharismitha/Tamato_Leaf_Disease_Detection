from django import forms
from .models import DetectionRecord

class DetectionForm(forms.ModelForm):

    class Meta:
        model = DetectionRecord
        fields = ['image']


"""
This form allows users to select and upload tomato leaf images.
"""