from django.contrib import admin
from .models import DetectionRecord

@admin.register(DetectionRecord)
class DetectionRecordAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'disease_name',
        'confidence',
        'status',
        'created_at'
    )

    list_filter = ('status', 'disease_name')
    search_fields = ('disease_name',)