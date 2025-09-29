import qrcode
from django.shortcuts import render
from qrgen.forms import QRCODEForm
import os
from django.conf import settings
from django.http import JsonResponse
from django.core.files.storage import FileSystemStorage
from django.views.decorators.csrf import csrf_exempt   # ✅ added


@csrf_exempt   # ✅ disable CSRF just for this endpoint
def generate_qr_code(request):
    if request.method == 'POST':
        form = QRCODEForm(request.POST, request.FILES)  # ✅ include request.FILES
        if form.is_valid():
            data = form.cleaned_data.get('data')
            url = form.cleaned_data.get('url')
            uploaded_file = form.cleaned_data.get('file')

            # Priority: file > URL > data
            if uploaded_file:
                fs = FileSystemStorage()
                filename = fs.save(uploaded_file.name, uploaded_file)
                file_url = request.build_absolute_uri(fs.url(filename))
                qr_data = file_url
            elif url:
                qr_data = url
            else:
                qr_data = data or "No input provided"

            # Generate QR code
            qr = qrcode.make(qr_data)
            file_name = (data or "qr").replace(" ", "_") + "_Qr_code.png"
            file_path = os.path.join(settings.MEDIA_ROOT, file_name)
            qr.save(file_path)

            # Create image URL
            image_url = request.build_absolute_uri(os.path.join(settings.MEDIA_URL, file_name))
            return JsonResponse({"success": True, "file_url": image_url})

        # ✅ Always return JSON even if form is invalid
        return JsonResponse({"success": False, "error": "Invalid form"}, status=400)

    # ✅ Always return JSON for non-POST requests
    return JsonResponse({"success": False, "error": "Invalid request"}, status=405)
