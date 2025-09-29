from django.contrib import admin
from .models import QRCode  # Import your model

@admin.register(QRCode)
class QRCodeAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'data', 'url', 'file')  # Example fields
    search_fields = ('data', 'url')
