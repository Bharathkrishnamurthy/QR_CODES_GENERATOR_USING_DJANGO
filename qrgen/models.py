from django.db import models

class QRCode(models.Model):
    data = models.TextField(blank=True, null=True)   # Text data
    url = models.URLField(blank=True, null=True)     # URL data
    file = models.FileField(upload_to='uploads/', blank=True, null=True)  # Uploaded file
    qr_image = models.ImageField(upload_to='qr_codes/', blank=True, null=True)  # Generated QR code image
    created_at = models.DateTimeField(auto_now_add=True)  # Timestamp

    def __str__(self):
        # Show meaningful info instead of just ID
        if self.url:
            return f"QR for URL: {self.url}"
        elif self.data:
            return f"QR for Data: {self.data[:30]}..."  # Preview first 30 chars
        elif self.file:
            return f"QR for File: {self.file.name}"
        return f"QR Code {self.id} ({self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"
