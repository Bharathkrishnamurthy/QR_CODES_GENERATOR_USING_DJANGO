from django.shortcuts import render
import qrcode
from .forms import QRCODEForm
from django.core.files.storage import FileSystemStorage
import os

def generate_qr_code(request):
    qr_code_url = None

    if request.method == 'POST':
        form = QRCODEForm(request.POST, request.FILES)

        if form.is_valid():
            data = form.cleaned_data.get('data')
            url = form.cleaned_data.get('url')
            file = form.cleaned_data.get('file')

            content = ''
            if url:
                content = url
            elif data:
                content = data
            elif file:
                fs = FileSystemStorage()
                filename = fs.save(file.name, file)
                uploaded_file_url = fs.url(filename)
                content = request.build_absolute_uri(uploaded_file_url)

            if content:
                img = qrcode.make(content)

                # Ensure media directory exists
                media_root = os.path.join(os.getcwd(), 'media')
                os.makedirs(media_root, exist_ok=True)

                qr_filename = "qr_code.png"
                qr_path = os.path.join(media_root, qr_filename)
                img.save(qr_path)

                qr_code_url = request.build_absolute_uri(f'/media/{qr_filename}')
    else:
        form = QRCODEForm()

    return render(request, 'generate_qr_code.html', {
        'form': form,
        'qr_code_url': qr_code_url
    })
